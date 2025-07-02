import sys
import os
import json
import importlib.util
import getpass
from assistant import logger, dependency_check, config as config_module
import time

# 1. Dependency check
missing = dependency_check.check_dependencies()
if missing:
    print(f"Missing dependencies: {', '.join(missing)}. Please install them from requirements.txt.")
    sys.exit(1)

# 2. Load config
config = config_module.load_config()

# 3. Authenticate user
for _ in range(3):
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

def play_gif_mp3(gif_path, mp3_path):
    # Show GIF in main thread
    root = tk.Tk()
    root.title('Welcome')
    root.attributes('-topmost', True)
    img = Image.open(gif_path)
    orig_width, orig_height = img.size
    new_width = int(orig_width * 3.5)
    new_height = int(orig_height * 3.5)
    lbl = tk.Label(root)
    lbl.pack()
    # Play GIF at 0.8x speed (multiply durations by 1.25)
    frames = [ImageTk.PhotoImage(frame.copy().convert('RGBA').resize((new_width, new_height), Image.Resampling.LANCZOS)) for frame in ImageSequence.Iterator(img)]
    durations = [int(frame.info.get('duration', 100) * 1.25) for frame in ImageSequence.Iterator(img)]
    audio_thread_ref = {'thread': None}  # type: dict[str, threading.Thread | None]
    def play_audio():
        playsound(mp3_path)
    def play_once(idx=0):
        if idx == 0:
            # Start audio at the same time as GIF
            t = threading.Thread(target=play_audio, daemon=True)
            t.start()
            audio_thread_ref['thread'] = t
        if idx < len(frames):
            lbl.config(image=frames[idx])
            root.after(durations[idx], play_once, idx + 1)
        else:
            t = audio_thread_ref['thread']
            if t is not None and t.is_alive():
                root.after(100, play_once, idx)
            else:
                root.destroy()
    play_once()
    root.mainloop()
    t = audio_thread_ref['thread']
    if t is not None:
        t.join()

GIF_PATH = "intro.gif"
MP3_PATH = "intro.mp3"
if os.path.exists(GIF_PATH) and os.path.exists(MP3_PATH):
    play_gif_mp3(GIF_PATH, MP3_PATH)
print("Intro finished. You can now launch the GUI by voice or text command.")

# 4. Initialize logging
logger.setup_logger(config['file_paths']['log'])

# 5. Start main assistant loop (voice/text command interface)
from assistant import main
main.start_assistant(config)

# Note: For future, you can add more animations (e.g., animated backgrounds, pulsing effects) in the GUI by using Canvas, updating widget colors, or using GIFs/PNGs as overlays. 