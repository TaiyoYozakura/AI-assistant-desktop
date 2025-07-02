import pyautogui
import pytesseract
from pygments.lexers import guess_lexer, get_lexer_by_name
from pygments.util import ClassNotFound
import os
from assistant.overlay import show_overlay

def analyze_code_on_screen(claude_api_key, gui_callback=None):
    # 1. Take screenshot
    screenshot_path = 'screen_code.png'
    image = pyautogui.screenshot()
    image.save(screenshot_path)
    # 2. OCR
    text = pytesseract.image_to_string(image)
    if not text.strip():
        show_overlay('No code detected on screen.')
        return 'No code detected.'
    # 3. Language detection using pygments
    try:
        lexer = guess_lexer(text)
        lang = lexer.name
    except ClassNotFound:
        lang = 'Unknown'
    # 4. User confirmation
    show_overlay(f'Detected {lang}. Sending to Claude...')
    # 5. Claude API call (stub)
    # You must implement the actual Claude API call with your key
    # For now, just return the detected code and language
    result = f"Detected language: {lang}\nExtracted code:\n{text}\n(Claude analysis would go here.)"
    if gui_callback:
        gui_callback(result)
    return result 