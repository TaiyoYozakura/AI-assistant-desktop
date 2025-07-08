# Enhanced Voice Recognition Module for JARVIS A.I.
# This module improves voice recognition with offline capabilities,
# noise filtering, and better context awareness

import speech_recognition as sr
import os
import json
import numpy as np
from datetime import datetime
from pydub import AudioSegment
from pydub.silence import split_on_silence

class EnhancedVoiceRecognition:
    def __init__(self, config_path=None):
        """Initialize the enhanced voice recognition system"""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Default configuration
        self.config = {
            "energy_threshold": 300,  # Minimum audio energy to consider for recording
            "dynamic_energy_threshold": True,  # Automatically adjust for ambient noise
            "pause_threshold": 0.8,  # Seconds of non-speaking audio before a phrase is considered complete
            "noise_reduction": True,  # Apply noise reduction
            "offline_mode": False,  # Use offline recognition when available
            "timeout": 5,  # Maximum seconds to wait for a phrase
            "phrase_time_limit": 15,  # Maximum seconds for a phrase
            "language": "en-US"  # Default language
        }
        
        # Load custom configuration if provided
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    custom_config = json.load(f)
                    self.config.update(custom_config.get("voice_recognition", {}))
            except Exception as e:
                print(f"Error loading voice recognition config: {e}")
        
        # Configure recognizer
        self.recognizer.energy_threshold = self.config["energy_threshold"]
        self.recognizer.dynamic_energy_threshold = self.config["dynamic_energy_threshold"]
        self.recognizer.pause_threshold = self.config["pause_threshold"]
        
        # Initialize noise profile
        self.noise_profile = None
        
        # History for context awareness
        self.command_history = []
        
        # Calibrate on initialization
        self.calibrate()
    
    def calibrate(self, duration=2):
        """Calibrate the recognizer for ambient noise"""
        print("Calibrating for ambient noise. Please remain silent...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=duration)
            # Store noise profile for advanced filtering
            if self.config["noise_reduction"]:
                try:
                    audio_data = self.recognizer.listen(source, timeout=duration)
                    self.noise_profile = audio_data
                except sr.WaitTimeoutError:
                    pass
        print("Calibration complete. Energy threshold set to {}".format(self.recognizer.energy_threshold))
    
    def reduce_noise(self, audio_data):
        """Apply noise reduction to audio data"""
        if not self.noise_profile or not self.config["noise_reduction"]:
            return audio_data
        
        try:
            # Convert audio data to AudioSegment
            audio_segment = AudioSegment.from_file(
                audio_data.get_wav_data(),
                format="wav"
            )
            
            # Split audio on silence
            chunks = split_on_silence(
                audio_segment,
                min_silence_len=500,
                silence_thresh=audio_segment.dBFS-14,
                keep_silence=500
            )
            
            # Combine chunks with reduced noise
            cleaned_audio = AudioSegment.empty()
            for chunk in chunks:
                cleaned_audio += chunk
            
            # Convert back to AudioData
            return sr.AudioData(
                cleaned_audio.raw_data,
                cleaned_audio.frame_rate,
                cleaned_audio.sample_width
            )
        except Exception as e:
            print(f"Noise reduction failed: {e}")
            return audio_data
    
    def recognize(self, timeout=None, phrase_time_limit=None):
        """Recognize speech with enhanced features"""
        if timeout is None:
            timeout = self.config["timeout"]
        if phrase_time_limit is None:
            phrase_time_limit = self.config["phrase_time_limit"]
        
        try:
            with self.microphone as source:
                print("Listening...")
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
                
                # Apply noise reduction if enabled
                if self.config["noise_reduction"]:
                    audio = self.reduce_noise(audio)
                
                # Try offline recognition first if enabled
                text = None
                if self.config["offline_mode"]:
                    try:
                        # Attempt to use offline recognition
                        text = self.recognizer.recognize_sphinx(audio, language=self.config["language"])
                        print("Offline recognition result: {}".format(text))
                    except:
                        # Fall back to online if offline fails
                        pass
                
                # Use Google recognition if offline failed or is disabled
                if text is None:
                    text = self.recognizer.recognize_google(audio, language=self.config["language"])
                    print("Google recognition result: {}".format(text))
                
                # Store in history for context awareness
                self.command_history.append({
                    "text": text,
                    "timestamp": datetime.now().isoformat()
                })
                
                # Keep history limited to last 10 commands
                if len(self.command_history) > 10:
                    self.command_history = self.command_history[-10:]
                
                return text
                
        except sr.WaitTimeoutError:
            print("Listening timed out. No speech detected.")
            return ""
        except sr.UnknownValueError:
            print("Could not understand audio")
            return ""
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
            return ""
        except Exception as e:
            print(f"Error in speech recognition: {e}")
            return ""
    
    def get_context(self):
        """Return recent command history for context awareness"""
        return self.command_history
    
    def recognize_speech(self):
        """Main method to recognize speech - used by JARVIS main.py"""
        return self.recognize()
    
    def save_config(self, config_path):
        """Save current configuration to file"""
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(config_path), exist_ok=True)
            
            # Load existing config if it exists
            full_config = {}
            if os.path.exists(config_path):
                with open(config_path, 'r') as f:
                    full_config = json.load(f)
            
            # Update voice recognition section
            full_config["voice_recognition"] = self.config
            
            # Save updated config
            with open(config_path, 'w') as f:
                json.dump(full_config, f, indent=4)
                
            print(f"Voice recognition configuration saved to {config_path}")
            return True
        except Exception as e:
            print(f"Error saving voice recognition config: {e}")
            return False

# Example usage
if __name__ == "__main__":
    # Create instance with default settings
    voice_recognition = EnhancedVoiceRecognition()
    
    # Listen for a command
    print("Say something...")
    text = voice_recognition.recognize()
    print(f"You said: {text}")