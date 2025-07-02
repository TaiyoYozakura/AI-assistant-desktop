import speech_recognition as sr
import pyttsx3
from assistant import logger

recognizer = sr.Recognizer()
tts_engine = pyttsx3.init()

def speak(text):
    logger.info(f"Assistant says: {text}")
    tts_engine.say(text)
    tts_engine.runAndWait()

def listen_command(timeout=5):
    with sr.Microphone() as source:
        logger.info("Listening for command...")
        audio = recognizer.listen(source, timeout=timeout)
    try:
        command = recognizer.recognize_google(audio)
        logger.info(f"Heard: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return None
    except Exception as e:
        logger.error(f"Speech recognition error: {e}")
        speak("There was an error with speech recognition.")
        return None 