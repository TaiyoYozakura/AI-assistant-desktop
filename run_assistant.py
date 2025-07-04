import sys
import os
import json
import importlib.util
import getpass
from assistant import logger, dependency_check, config as config_module
import time

# 1. Dependency check
missing = dependency_check.check_dependencies()
if missing:
    print(f"Missing dependencies: {', '.join(missing)}. Please install them from requirements.txt.")
    sys.exit(1)

# 2. Load config
config = config_module.load_config()

# 3. Authenticate user
for _ in range(3):
    password = getpass.getpass(f"Enter password for {config['assistant_name']}: ")
    if password == config['password']:
        break
    print("Incorrect password.")
else:
    print("Too many failed attempts. Exiting.")
    sys.exit(1)

# 3.5 Play intro GIF and MP3 in sync, play GIF once at normal speed, keep window open until audio is done
# Remove any tkinter, PIL, or GUI code for intro. Only play MP3 if needed.

# 4. Initialize logging
logger.setup_logger(config['file_paths']['log'])

# Launch the GUI after intro
from assistant.gui import launch_gui
launch_gui(config)

# 5. Start main assistant loop (voice/text command interface)
from assistant import main
main.start_assistant(config)

# Note: For future, you can add more animations (e.g., animated backgrounds, pulsing effects) in the GUI by using Canvas, updating widget colors, or using GIFs/PNGs as overlays. 