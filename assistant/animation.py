import tkinter as tk
from PIL import Image, ImageTk, ImageSequence
import threading
from playsound import playsound
from assistant import logger
import time

def play_intro(gif_path, mp3_path):
    def play_sound():
        try:
            playsound(mp3_path)
        except Exception as e:
            logger.error(f"Intro sound error: {e}")
    def show_gif():
        root = tk.Tk()
        root.title('Welcome')
        img = Image.open(gif_path)
        lbl = tk.Label(root)
        lbl.pack()
        frames = [ImageTk.PhotoImage(frame.copy().convert('RGBA')) for frame in ImageSequence.Iterator(img)]
        def update(idx=0):
            lbl.config(image=frames[idx])
            idx = (idx + 1) % len(frames)
            root.after(50, update, idx)
        update()
        root.after(int(img.info.get('duration', 2000)), root.destroy)
        root.mainloop()
    t1 = threading.Thread(target=play_sound)
    t2 = threading.Thread(target=show_gif)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    logger.info('Intro animation and sound played.') 