import os
from assistant import logger, voice

def open_docs(path='USER_GUIDE.md'):
    if os.path.exists(path):
        os.startfile(path)
        logger.info(f"Opened documentation: {path}")
        voice.speak("Opening user guide.")
    else:
        logger.error(f"Documentation not found: {path}")
        voice.speak("User guide not found.")

def open_commands(path='commands.md'):
    if os.path.exists(path):
        os.startfile(path)
        logger.info(f"Opened command list: {path}")
        voice.speak("Opening command list.")
    else:
        logger.error(f"Command list not found: {path}")
        voice.speak("Command list not found.") 