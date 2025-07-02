import os
from assistant import logger, voice
from assistant.utils import is_admin

HOSTS_PATH = r'C:\Windows\System32\drivers\etc\hosts'
BLOCKED_SITES = [
    'www.youtube.com', 'youtube.com', 'www.facebook.com', 'facebook.com',
    'www.twitter.com', 'twitter.com', 'www.instagram.com', 'instagram.com'
]

FOCUS_MARKER = '# JARVIS FOCUS MODE'


def block_sites():
    if not is_admin():
        logger.error('Focus mode requires admin rights.')
        voice.speak('Focus mode requires admin rights.')
        return
    with open(HOSTS_PATH, 'a') as f:
        f.write(f'\n{FOCUS_MARKER}\n')
        for site in BLOCKED_SITES:
            f.write(f'127.0.0.1 {site}\n')
    logger.info('Blocked distracting sites.')
    voice.speak('Distracting sites blocked.')

def unblock_sites():
    if not is_admin():
        logger.error('Unblocking requires admin rights.')
        voice.speak('Unblocking requires admin rights.')
        return
    with open(HOSTS_PATH, 'r') as f:
        lines = f.readlines()
    with open(HOSTS_PATH, 'w') as f:
        skip = False
        for line in lines:
            if line.strip() == FOCUS_MARKER:
                skip = True
                continue
            if skip and (line.startswith('127.0.0.1') and any(site in line for site in BLOCKED_SITES)):
                continue
            if skip and not line.startswith('127.0.0.1'):
                skip = False
            f.write(line)
    logger.info('Unblocked distracting sites.')
    voice.speak('Distracting sites unblocked.') 