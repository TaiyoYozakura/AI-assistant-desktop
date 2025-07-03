import sys
import os
import json
import importlib.util
import getpass
from assistant import logger, dependency_check, config as config_module
import time
import speech_recognition as sr

def get_password_voice():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    print("Please say your password...")
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
    try:
        password = recognizer.recognize_google(audio)  # type: ignore[attr-defined]
        print(f"You said: {password}")
        return password
    except Exception as e:
        print("Sorry, could not understand your voice.")
        return None

if __name__ == "__main__":
    if '--test' in sys.argv:
        print("Running integration test harness (assistant/test_harness.py)...")
        os.system("python assistant/test_harness.py")
        print("\nRunning unit tests (tests/test_commands.py)...")
        os.system("python -m unittest tests/test_commands.py")
        print("\nTo run semi-automated voice tests, use: python assistant/voice_test.py (if implemented)")
        print("To run GUI automation tests, use: python assistant/gui_automation.py (if implemented)")
        sys.exit(0)

    # 1. Dependency check
    missing = dependency_check.check_dependencies()
    if missing:
        print(f"Missing dependencies: {', '.join(missing)}. Please install them from requirements.txt.")
        sys.exit(1)

    # 2. Load config
    config = config_module.load_config()

    # 3. Authenticate user
    for _ in range(3):
        method = input("Type 'v' for voice password or press Enter to type: ").strip().lower()
        if method == 'v':
            password = get_password_voice()
        else:
            password = getpass.getpass(f"Enter password for {config['assistant_name']}: ")
        if password == config['password']:
            break
        print("Incorrect password.")
    else:
        print("Too many failed attempts. Exiting.")
        sys.exit(1)

    # 3.5 Play intro GIF and MP3 in sync, play GIF once at normal speed, keep window open until audio is done
    import threading
    from playsound import playsound
    import tkinter as tk
    from PIL import Image, ImageTk, ImageSequence

    def play_gif_mp3(gif_path, mp3_path, total_duration=8.0):
        root = tk.Tk()
        root.title('Welcome')
        root.attributes('-topmost', True)
        img = Image.open(gif_path)
        orig_width, orig_height = img.size
        new_width = int(orig_width * 3.5)
        new_height = int(orig_height * 3.5)
        lbl = tk.Label(root)
        lbl.pack()
        frames = [ImageTk.PhotoImage(frame.copy().convert('RGBA').resize((new_width, new_height), Image.Resampling.LANCZOS)) for frame in ImageSequence.Iterator(img)]
        n_frames = len(frames)
        per_frame = int((total_duration * 1000) / n_frames)  # duration in ms
        def play_audio():
            playsound(mp3_path)
        def play_once(idx=0):
            if idx == 0:
                t = threading.Thread(target=play_audio, daemon=True)
                t.start()
            if idx < n_frames:
                lbl.config(image=frames[idx])
                root.after(per_frame, play_once, idx + 1)
            else:
                root.destroy()
        play_once()
        root.after(int(total_duration * 1000), root.destroy)  # Ensure window closes after 8s
        root.mainloop()

    GIF_PATH = "intro.gif"
    MP3_PATH = "intro.mp3"
    if os.path.exists(GIF_PATH) and os.path.exists(MP3_PATH):
        play_gif_mp3(GIF_PATH, MP3_PATH, total_duration=8.0)
    print("Intro finished. You can now launch the GUI by voice or text command.")

    # 4. Initialize logging
    logger.setup_logger(config['file_paths']['log'])

    # 5. Start main assistant loop (voice/text command interface)
    from assistant import main
    main.start_assistant(config)

# Note: For future, you can add more animations (e.g., animated backgrounds, pulsing effects) in the GUI by using Canvas, updating widget colors, or using GIFs/PNGs as overlays. 