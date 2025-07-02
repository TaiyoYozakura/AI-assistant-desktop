import os
import webbrowser
from assistant import logger, voice
from playsound import playsound

def play_audio(query):
    try:
        from selenium import webdriver
        from selenium.webdriver.common.by import By
        from selenium.webdriver.common.keys import Keys
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        import time
        options = webdriver.ChromeOptions()
        options.add_argument('--headless=new')
        options.add_argument('--disable-gpu')
        options.add_argument('--no-sandbox')
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        driver.get('https://music.youtube.com/')
        time.sleep(2)
        search_box = driver.find_element(By.tag_name, 'input')
        search_box.send_keys(query)
        search_box.send_keys(Keys.RETURN)
        time.sleep(3)
        # Click the first song result
        results = driver.find_elements(By.CSS_SELECTOR, 'ytmusic-shelf-renderer ytmusic-responsive-list-item-renderer')
        if results:
            results[0].click()
            logger.info(f"Autoplaying first result for '{query}' on YouTube Music.")
            voice.speak(f"Playing {query} on YouTube Music.")
            time.sleep(5)  # Let it play for a bit before closing headless browser
        else:
            logger.info(f"No results found for '{query}' on YouTube Music. Opening search page.")
            voice.speak(f"No results found. Opening search page.")
            driver.quit()
            yt_music_url = f'https://music.youtube.com/search?q={query.replace(" ", "+")}'
            webbrowser.open(yt_music_url)
            return
        driver.quit()
    except Exception as e:
        logger.error(f"Selenium autoplay failed: {e}")
        yt_music_url = f'https://music.youtube.com/search?q={query.replace(" ", "+")}'
        webbrowser.open(yt_music_url)
        voice.speak(f"Searching for {query} on YouTube Music.")

def play_audio_local(file_path):
    if not os.path.exists(file_path):
        logger.error(f"Audio file not found: {file_path}")
        voice.speak("Audio file not found.")
        return
    try:
        playsound(file_path)
        logger.info(f"Playing audio: {file_path}")
        voice.speak("Playing audio.")
    except Exception as e:
        logger.error(f"Failed to play audio: {e}")
        voice.speak("Failed to play audio.") 