import json
import os
HISTORY_PATH = 'command_history.json'
def load_history():
    if not os.path.exists(HISTORY_PATH):
        return []
    with open(HISTORY_PATH, 'r') as f:
        return json.load(f)
def save_history(history):
    with open(HISTORY_PATH, 'w') as f:
        json.dump(history, f, indent=2)
history = load_history()
def add_command(cmd):
    history.append(cmd)
    save_history(history)
def get_history():
    return history 