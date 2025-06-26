import speech_recognition as sr
import pyttsx3
import sys

# Initialize Text-to-Speech engine
try:
    engine = pyttsx3.init()
except Exception as e:
    print(f"Error initializing TTS engine: {e}")
    print("Please ensure you have a TTS engine installed and configured.")
    sys.exit(1)


def speak(text):
    """Converts text to speech."""
    print(f"JARVIS: {text}")
    engine.say(text)
    engine.runAndWait()


def listen():
    """Listens for a command from the user and returns it as text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        print("Recognizing...")
        # Use Google's speech recognition with support for English and Hindi
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
        return query.lower()
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        return ""
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
        speak("I'm having trouble connecting to the network. Please check your internet connection.")
        return ""
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return ""

if __name__ == '__main__':
    # This is a test to make sure the engine is working
    speak("Hello! I am JARVIS. How can I help you today?")
    command = listen()
    if command:
        speak(f"You said: {command}")