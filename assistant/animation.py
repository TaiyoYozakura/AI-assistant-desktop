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
        # Remove all tkinter, PIL, and GUI code from this file.
        pass
    t1 = threading.Thread(target=play_sound)
    t2 = threading.Thread(target=show_gif)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    logger.info('Intro animation and sound played.') 