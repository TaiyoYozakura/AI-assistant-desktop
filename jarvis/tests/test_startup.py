#!/usr/bin/env python3
"""
Test startup without problematic imports
"""

import datetime
import time
import webbrowser
import pyttsx3
import speech_recognition
import requests
from bs4 import BeautifulSoup
import os
import pyautogui
import random
from plyer import notification
from pygame import mixer
import speedtest
import sys

print("🔍 Testing startup...")

# Password check at the very beginning
def check_password():
    for i in range(3):
        a = input("Enter Password to open Jarvis :- ")
        pw_file = open("jarvis/config/password.txt","r")
        pw = pw_file.read()
        pw_file.close()
        if (a==pw):
            print("WELCOME SIR ! JARVIS is now listening for commands...")
            return True
        elif (i==2 and a!=pw):
            print("Access denied. Exiting...")
            exit()
        elif (a!=pw):
            print("Try Again")
    return False

# Initialize speech engine
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
rate = engine.setProperty("rate",170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def takeCommand():
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source,0,4)

    try:
        print("Understanding..")
        query  = r.recognize_google(audio,language='en-in')
        print(f"You Said: {query}\n")
    except Exception as e:
        print("Say that again")
        return "None"
    return query

if __name__ == "__main__":
    print("🎤 Starting JARVIS...")
    
    # Check password first (before any listening)
    if not check_password():
        exit()
    
    # Start listening immediately after password check
    print("🎤 JARVIS is ready! You can start giving commands...")
    speak("JARVIS is ready and listening")
    
    # Simple test loop
    while True:
        query = takeCommand().lower()
        if query == "none":
            continue
        
        print(f"DEBUG: Processing query: '{query}'")
        
        if "hello" in query:
            speak("Hello sir, how are you?")
        elif "finally sleep" in query:
            speak("Going to sleep,sir")
            print("Exiting JARVIS...")
            exit()
        elif "exit" in query:
            speak("Exiting JARVIS")
            exit() 