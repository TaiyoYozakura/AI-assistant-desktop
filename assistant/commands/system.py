import os
from assistant import logger, voice
from assistant.utils import is_admin

def shutdown():
    if is_admin():
        os.system('shutdown /s /t 1')
        logger.info("System shutting down.")
        voice.speak("Shutting down.")
    else:
        logger.error("Shutdown requires admin rights.")
        voice.speak("Shutdown requires admin rights.")

def restart():
    if is_admin():
        os.system('shutdown /r /t 1')
        logger.info("System restarting.")
        voice.speak("Restarting.")
    else:
        logger.error("Restart requires admin rights.")
        voice.speak("Restart requires admin rights.")

def sleep():
    os.system('rundll32.exe powrprof.dll,SetSuspendState 0,1,0')
    logger.info("System sleeping.")
    voice.speak("Going to sleep.")

def reload_graphics_driver():
    if is_admin():
        os.system('devmgmt.msc')
        logger.info("Opened Device Manager for graphics driver reload.")
        voice.speak("Opening Device Manager. Please reload your graphics driver manually.")
    else:
        logger.error("Reloading graphics driver requires admin rights.")
        voice.speak("Reloading graphics driver requires admin rights.") 