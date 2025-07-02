from googletrans import Translator
from assistant import logger, voice

translator = Translator()

def translate_text(text, dest='en'):
    try:
        result = translator.translate(text, dest=dest)
        logger.info(f"Translated '{text}' to {dest}: {result.text}")
        voice.speak(result.text)
        return result.text
    except Exception as e:
        logger.error(f"Translation error: {e}")
        voice.speak("Translation failed.")
        return None 