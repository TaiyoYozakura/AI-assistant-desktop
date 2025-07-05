import pyttsx3
import datetime
import sys
import os

# Add utils directory to path for importing config manager
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'utils'))
from config_manager import config

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", config.get_speech_rate())

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def greetMe():
    hour  = int(datetime.datetime.now().hour)
    if hour>=0 and hour<=12:
        speak("Morning sir")
    elif hour >12 and hour<=18:
        speak("Afternoon sir")
    else:
        speak("Evening sir")
    speak("Ready")

