import requests
from assistant import logger, voice

# For demo, city and API keys should be in config
WEATHER_API_KEY = ''  # Add your OpenWeatherMap API key
NEWS_API_KEY = '0f199bd4a3e8497fb61f803fa4710931'
NEWS_API_URL = 'https://newsapi.org/v2/top-headlines?country=in&category={category}&apiKey=' + NEWS_API_KEY

def get_weather(city):
    if not WEATHER_API_KEY:
        voice.speak("Weather API key not set.")
        return
    url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric'
    try:
        resp = requests.get(url)
        data = resp.json()
        if data.get('main'):
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            msg = f"Current weather in {city}: {temp}°C, {desc}."
            logger.info(msg)
            voice.speak(msg)
        else:
            voice.speak("Could not get weather data.")
    except Exception as e:
        logger.error(f"Weather error: {e}")
        voice.speak("Weather request failed.")

def get_news(category='technology'):
    valid_categories = ['business', 'entertainment', 'health', 'science', 'sports', 'technology']
    if category not in valid_categories:
        voice.speak(f"Invalid news category. Choose from {', '.join(valid_categories)}.")
        return
    url = NEWS_API_URL.format(category=category)
    try:
        resp = requests.get(url)
        data = resp.json()
        articles = data.get('articles', [])[:5]
        if articles:
            for a in articles:
                voice.speak(a['title'])
            logger.info(f"Read top {category} news headlines.")
        else:
            voice.speak(f"No {category} news found.")
    except Exception as e:
        logger.error(f"News error: {e}")
        voice.speak(f"{category.capitalize()} news request failed.") 