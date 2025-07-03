from assistant import main, logger, command_parser

# Mock config for testing
config = {
    "assistant_name": "Jarvis",
    "hotword": "jarvis",
    "password": "vision",
    "porcupine_access_key": "YOUR_KEY",
    "file_paths": {
        "log": "assistant.log",
        "tasks": "tasks.json",
        "reminders": "reminders.json",
        "plugins": "assistant/plugins"
    }
}

test_commands = [
    "add task buy milk",
    "show tasks",
    "clear tasks",
    "add reminder call mom",
    "show reminders",
    "clear reminders",
    "set alarm 07:00 wake up",
    "take screenshot",
    "shutdown",
    "restart",
    "sleep",
    "reload graphics driver",
    "translate hello to spanish",
    "weather in London",
    "news technology",
    "wikipedia Python",
    "focus mode on",
    "focus mode off",
    "play intro.mp3",
    "open docs",
    "open commands",
    "change name to Friday",
    "change hotword to computer",
    "change password to newpass",
    "goto sleep",
    "open assistant"
]

for cmd in test_commands:
    print(f"Testing command: {cmd}")
    action, args = command_parser.parse_command(cmd)
    print(f"Action: {action}, Args: {args}")
    # Optionally, call the actual handler here for full integration
    # For example: main.handle_command(action, args, config) 