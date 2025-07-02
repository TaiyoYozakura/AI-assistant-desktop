import json
import os
from assistant import logger, voice

def get_reminders_path(config):
    return config['file_paths']['reminders']

def add_reminder(config, note):
    path = get_reminders_path(config)
    reminders = []
    if os.path.exists(path):
        with open(path, 'r') as f:
            reminders = json.load(f)
    reminders.append(note)
    with open(path, 'w') as f:
        json.dump(reminders, f)
    logger.info(f"Reminder added: {note}")
    voice.speak(f"Reminder added: {note}")

def show_reminders(config):
    path = get_reminders_path(config)
    if not os.path.exists(path):
        voice.speak("No reminders found.")
        return []
    with open(path, 'r') as f:
        reminders = json.load(f)
    if not reminders:
        voice.speak("No reminders found.")
    else:
        voice.speak(f"You have {len(reminders)} reminders.")
        for r in reminders:
            voice.speak(r)
    return reminders

def clear_reminders(config):
    path = get_reminders_path(config)
    with open(path, 'w') as f:
        json.dump([], f)
    logger.info("All reminders cleared.")
    voice.speak("All reminders cleared.") 