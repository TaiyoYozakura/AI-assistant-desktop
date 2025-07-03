import re
from assistant import logger

COMMAND_PATTERNS = [
    (r'open (?!gui$|assistant$)(.+)', 'open_app'),
    (r'close (.+)', 'close_app'),
    (r'go to (.+)', 'open_website'),
    (r'add task (.+)', 'add_task'),
    (r'show tasks', 'show_tasks'),
    (r'clear tasks', 'clear_tasks'),
    (r'add reminder (.+)', 'add_reminder'),
    (r'show reminders', 'show_reminders'),
    (r'clear reminders', 'clear_reminders'),
    (r'set alarm (\d{2}:\d{2}) (.+)', 'set_alarm'),
    (r'take screenshot', 'take_screenshot'),
    (r'finally sleep', 'shutdown_cmd'),
    (r'restart', 'restart'),
    (r'sleep', 'sleep'),
    (r'reload graphics driver', 'reload_graphics_driver'),
    (r'translate (.+) to (\w+)', 'translate_text'),
    (r'weather in (.+)', 'get_weather'),
    (r'news (business|entertainment|health|science|sports|technology)', 'get_news'),
    (r'wikipedia (.+)', 'search_wikipedia'),
    (r'focus mode on', 'block_sites'),
    (r'focus mode off', 'unblock_sites'),
    (r'play (.+)', 'play_audio'),
    (r'open docs', 'open_docs'),
    (r'change name to (.+)', 'change_name'),
    (r'change hotword to (.+)', 'change_hotword'),
    (r'change password to (.+)', 'change_password'),
    (r'open commands', 'open_commands'),
    (r'goto sleep', 'goto_sleep'),
    (r'open gui', 'open_gui'),
    (r'open assistant', 'open_gui'),
    (r'launch assistant', 'open_gui'),
    (r'show assistant', 'open_gui'),
    (r'start assistant', 'open_gui'),
    (r'display assistant', 'open_gui'),
    (r'activate assistant', 'open_gui'),
    (r'analyze code on screen', 'analyze_code_on_screen'),
]

def parse_command(command):
    for pattern, action in COMMAND_PATTERNS:
        match = re.match(pattern, command)
        if match:
            logger.info(f"Command matched: {action} with {match.groups()}")
            return action, match.groups()
    logger.info(f"Unknown command: {command}")
    return None, () 