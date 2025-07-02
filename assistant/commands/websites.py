import webbrowser
from assistant import logger, voice

WEBSITES = {
    'youtube': 'https://www.youtube.com',
    'gmail': 'https://mail.google.com',
    'github': 'https://github.com',
    'google': 'https://www.google.com',
    'youtube music': 'https://music.youtube.com'
}

def open_website(site):
    url = WEBSITES.get(site)
    if url:
        webbrowser.open(url)
        logger.info(f"Opened {site}.")
        voice.speak(f"Opening {site}.")
    else:
        logger.error(f"Website {site} not found.")
        voice.speak(f"I don't know how to open {site}.") 