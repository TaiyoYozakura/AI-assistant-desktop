import json
import os
from assistant import logger, voice

def get_tasks_path(config):
    return config['file_paths']['tasks']

def add_task(config, task):
    path = get_tasks_path(config)
    tasks = []
    if os.path.exists(path):
        with open(path, 'r') as f:
            tasks = json.load(f)
    tasks.append(task)
    with open(path, 'w') as f:
        json.dump(tasks, f)
    logger.info(f"Task added: {task}")
    voice.speak(f"Task added: {task}")

def show_tasks(config):
    path = get_tasks_path(config)
    if not os.path.exists(path):
        voice.speak("No tasks scheduled.")
        return []
    with open(path, 'r') as f:
        tasks = json.load(f)
    if not tasks:
        voice.speak("No tasks scheduled.")
    else:
        voice.speak(f"You have {len(tasks)} tasks.")
        for t in tasks:
            voice.speak(t)
    return tasks

def clear_tasks(config):
    path = get_tasks_path(config)
    with open(path, 'w') as f:
        json.dump([], f)
    logger.info("All tasks cleared.")
    voice.speak("All tasks cleared.") 