import wikipedia
from assistant import logger, voice

def search_wikipedia(query):
    try:
        summary = wikipedia.summary(query, sentences=2)
        logger.info(f"Wikipedia summary for {query}: {summary}")
        voice.speak(summary)
        return summary
    except Exception as e:
        logger.error(f"Wikipedia error: {e}")
        voice.speak("Could not find information on Wikipedia.")
        return None 