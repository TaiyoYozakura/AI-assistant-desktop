import pyautogui
from datetime import datetime
from assistant import logger, voice
import os

def take_screenshot():
    now = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'screenshot_{now}.png'
    pyautogui.screenshot(filename)
    logger.info(f"Screenshot saved as {filename}.")
    voice.speak(f"Screenshot saved as {filename}.")
    return filename 