# JARVIS-A.I. User Guide

## Setup Instructions
1. Install Python 3.8 or newer.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Edit `config.json` to set your assistant's name, hotword, and password.
4. (Optional) Add your API keys for weather/news in `assistant/commands/weather.py`.
5. Run the assistant:
   ```
   python run_assistant.py
   ```

## Usage Examples
- Say the hotword (e.g., "Hey Jarvis") and then a command, or type commands in the GUI or web dashboard.
- Example commands:
  - "open chrome"
  - "add task call mom at 5pm"
  - "news technology"
  - "change name to Alice"
  - "open commands"

## Troubleshooting Tips
- If the assistant doesn't respond, check your microphone and speakers.
- Make sure all dependencies are installed (`pip install -r requirements.txt`).
- Check `assistant.log` for error messages.
- For admin-required features (e.g., focus mode, shutdown), run Python as administrator.
- If you change the config, restart the assistant for changes to take effect.

## Command Reference
- For a full list of sample commands, say or type:
  - **"open commands"**
- Or open `commands.md` in your project directory.

## Features
- Voice command recognition (speech-to-text)
- Text-to-speech responses
- Application and website control
- Task scheduling, reminders, alarms
- Focus mode, translation, media controls
- Weather, news, Wikipedia, and more
- Plugin system, GUI, and web dashboard
- Customizable assistant name, hotword, and password (can be changed by voice)
- Documentation accessible by voice ("open docs", "open commands")
- Code analysis: Take a screenshot, extract code/errors, detect language (using pygments), and send to Claude for debugging 