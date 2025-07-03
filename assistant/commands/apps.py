import subprocess
import os
from assistant import logger, voice

APPS = {
    'chrome': r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    'vscode': r'C:\Users\asus\AppData\Local\Programs\Microsoft VS Code\Code.exe',
    'word': r'C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE',
    'excel': r'C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE',
    'paint': r'mspaint.exe',
    'cmd': r'cmd.exe',
    'explorer': r'explorer.exe'
}

PROCESSES = {
    'chrome': 'chrome.exe',
    'vscode': 'Code.exe',
    'word': 'WINWORD.EXE',
    'excel': 'EXCEL.EXE',
    'paint': 'mspaint.exe',
    'cmd': 'cmd.exe',
    'explorer': 'explorer.exe'
}

def open_app(app):
    if app in ('gui', 'assistant'):
        logger.error(f"'{app}' is not a standalone app. Use 'open assistant' or 'open gui' to launch the assistant GUI.")
        voice.speak(f"'{app}' is not a standalone app. Please say 'open assistant' or 'open gui' to launch the assistant GUI.")
        return
    path = APPS.get(app)
    if path:
        try:
            subprocess.Popen(path)
            logger.info(f"Opened {app}.")
            voice.speak(f"Opening {app}.")
        except Exception as e:
            logger.error(f"Failed to open {app}: {e}")
            voice.speak(f"Failed to open {app}.")
    else:
        logger.error(f"App {app} not found.")
        voice.speak(f"I don't know how to open {app}.")

def close_app(app):
    proc = PROCESSES.get(app)
    if proc:
        try:
            os.system(f'taskkill /f /im {proc}')
            logger.info(f"Closed {app}.")
            voice.speak(f"Closed {app}.")
        except Exception as e:
            logger.error(f"Failed to close {app}: {e}")
            voice.speak(f"Failed to close {app}.")
    else:
        logger.error(f"App {app} not found.")
        voice.speak(f"I don't know how to close {app}.") 