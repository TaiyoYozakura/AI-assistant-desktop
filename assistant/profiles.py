import json
import os
PROFILE_PATH = 'profiles.json'
def load_profiles():
    if not os.path.exists(PROFILE_PATH):
        return {}
    with open(PROFILE_PATH, 'r') as f:
        return json.load(f)
def save_profiles(profiles):
    with open(PROFILE_PATH, 'w') as f:
        json.dump(profiles, f, indent=2)
profiles = load_profiles()
current_user = None
def set_user(username):
    global current_user
    if username in profiles:
        current_user = username
    else:
        current_user = None
def get_user():
    return profiles.get(current_user, {}) 