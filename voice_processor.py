"""
Voice Processing Module
Handles speech recognition, text-to-speech, and language detection
"""

import speech_recognition as sr
import pyttsx3
import threading
import time
from langdetect import detect
from langdetect.lang_detect_exception import LangDetectException
import os
import queue

class VoiceProcessor:
    def __init__(self):
        self.audio_available = False
        
        try:
            # Initialize speech recognition
            self.recognizer = sr.Recognizer()
            self.microphone = sr.Microphone()
            
            # Initialize text-to-speech
            self.tts_engine = pyttsx3.init()
            self.setup_tts()
            
            # Wake words in both languages
            self.wake_words = {
                'en': ['jarvis', 'hey jarvis', 'hello jarvis'],
                'hi': ['जार्विस', 'हे जार्विस', 'हैलो जार्विस']
            }
            
            # Adjust for ambient noise
            self.calibrate_microphone()
            self.audio_available = True
            print("Voice processor initialized with audio support")
            
        except Exception as e:
            print(f"Audio system not available: {e}")
            print("Voice processor initialized in text-only mode")
            self.audio_available = False
            self.tts_engine = None
            self.recognizer = None
            self.microphone = None
    
    def setup_tts(self):
        """Setup text-to-speech engine"""
        try:
            # Get available voices
            voices = self.tts_engine.getProperty('voices')
            
            # Try to find a male voice (more Jarvis-like)
            male_voice = None
            for voice in voices:
                if 'male' in voice.name.lower() or 'david' in voice.name.lower():
                    male_voice = voice
                    break
            
            if male_voice:
                self.tts_engine.setProperty('voice', male_voice.id)
            
            # Set speech rate (slower for more dramatic effect)
            self.tts_engine.setProperty('rate', 160)
            
            # Set volume
            self.tts_engine.setProperty('volume', 0.9)
            
        except Exception as e:
            print(f"TTS setup error: {e}")
    
    def calibrate_microphone(self):
        """Calibrate microphone for ambient noise"""
        if not self.audio_available:
            return
        try:
            print("Calibrating microphone...")
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
            print("Microphone calibrated")
        except Exception as e:
            print(f"Microphone calibration error: {e}")
            self.audio_available = False
    
    def listen_for_wake_word(self, timeout=1):
        """Listen for wake word or direct commands"""
        if not self.audio_available:
            return None
        try:
            with self.microphone as source:
                # Listen for audio with timeout
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=5)
                return audio
        except sr.WaitTimeoutError:
            return None
        except Exception as e:
            print(f"Listen error: {e}")
            return None
    
    def process_audio(self, audio_data):
        """Process audio data and return text and language"""
        if not self.audio_available or not audio_data:
            return None, None
            
        try:
            # Try Google Speech Recognition first
            text = self.recognizer.recognize_google(audio_data, language='en-US')
            
            # Try Hindi if English fails
            if not text:
                text = self.recognizer.recognize_google(audio_data, language='hi-IN')
            
            if text:
                # Detect language
                language = self.detect_language(text)
                
                # Check if it contains wake word
                if self.contains_wake_word(text.lower(), language):
                    # Remove wake word from command
                    cleaned_text = self.remove_wake_word(text.lower(), language)
                    return cleaned_text.strip(), language
                
                # If no wake word, might be a direct command
                return text.strip(), language
            
        except sr.UnknownValueError:
            # Try Hindi recognition
            try:
                text = self.recognizer.recognize_google(audio_data, language='hi-IN')
                if text:
                    language = 'hi'
                    if self.contains_wake_word(text.lower(), language):
                        cleaned_text = self.remove_wake_word(text.lower(), language)
                        return cleaned_text.strip(), language
                    return text.strip(), language
            except:
                pass
            
        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
        
        return None, None
    
    def detect_language(self, text):
        """Detect language of text"""
        try:
            detected = detect(text)
            if detected == 'hi':
                return 'hi'
            else:
                return 'en'
        except LangDetectException:
            # Default to English if detection fails
            return 'en'
    
    def contains_wake_word(self, text, language):
        """Check if text contains wake word"""
        wake_words = self.wake_words.get(language, self.wake_words['en'])
        
        for wake_word in wake_words:
            if wake_word in text:
                return True
        
        return False
    
    def remove_wake_word(self, text, language):
        """Remove wake word from text"""
        wake_words = self.wake_words.get(language, self.wake_words['en'])
        
        for wake_word in wake_words:
            if wake_word in text:
                text = text.replace(wake_word, '', 1)
                break
        
        return text
    
    def speak(self, text, language='en'):
        """Convert text to speech"""
        if not self.audio_available:
            print(f"[TTS] {text}")
            return
            
        try:
            # Run TTS in separate thread to avoid blocking
            tts_thread = threading.Thread(target=self._speak_thread, args=(text, language))
            tts_thread.daemon = True
            tts_thread.start()
            
        except Exception as e:
            print(f"TTS error: {e}")
            print(f"[TTS] {text}")
    
    def _speak_thread(self, text, language):
        """TTS thread function"""
        if not self.audio_available or not self.tts_engine:
            return
            
        try:
            # Adjust voice for language if needed
            if language == 'hi':
                # Try to use Hindi voice if available
                voices = self.tts_engine.getProperty('voices')
                for voice in voices:
                    if 'hindi' in voice.name.lower() or 'hi' in voice.id.lower():
                        self.tts_engine.setProperty('voice', voice.id)
                        break
            
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
            
        except Exception as e:
            print(f"TTS thread error: {e}")
    
    def cleanup(self):
        """Cleanup voice processor"""
        if self.audio_available and self.tts_engine:
            try:
                self.tts_engine.stop()
            except:
                pass
