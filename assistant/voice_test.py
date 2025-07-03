import speech_recognition as sr
import os

# Scaffold for semi-automated voice testing
# You can use TTS to generate audio files for commands, or use pre-recorded .wav files
# Place your test audio files in a 'voice_tests/' directory
# Each file should contain a spoken command (e.g., 'add task buy milk')

def recognize_from_audio(audio_path):
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_path) as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio)
        print(f"Recognized from {audio_path}: {text}")
        return text
    except Exception as e:
        print(f"Could not recognize {audio_path}: {e}")
        return None

def run_voice_tests():
    test_dir = 'voice_tests'
    if not os.path.exists(test_dir):
        print(f"Test directory '{test_dir}' does not exist. Please add .wav files for testing.")
        return
    for fname in os.listdir(test_dir):
        if fname.endswith('.wav'):
            recognize_from_audio(os.path.join(test_dir, fname))

if __name__ == "__main__":
    run_voice_tests() 