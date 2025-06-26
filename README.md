# Jarvis AI Assistant - Iron Man Inspired Voice Assistant

A bilingual (Hindi/English) AI assistant inspired by Iron Man's J.A.R.V.I.S. with voice recognition, text-to-speech, and comprehensive system automation.

## Features

### Voice & AI Capabilities
- **Bilingual Support**: Automatic detection and response in Hindi and English
- **Voice Recognition**: Wake word detection ("Hey Jarvis", "जार्विस") 
- **Text-to-Speech**: Natural voice responses with language-appropriate voices
- **OpenAI Integration**: Intelligent conversations using GPT-4o
- **Manual Input**: Text-based commands as backup to voice

### System Automation
- **Application Launching**: VS Code, Chrome, Edge, GitHub Desktop, YouTube Music, Cursor IDE, etc.
- **Website Access**: Gmail, YouTube, Google Classroom, Microsoft Store
- **Folder Operations**: Open folders directly in VS Code
- **Web Search**: Voice-activated Google searches
- **System Information**: Time, date, calculations

### Interface
- **Iron Man Theme**: Dark interface with blue accent colors (#00BFFF, #1E90FF)
- **Animated Visualization**: Pulsing voice visualization effects
- **Real-time Status**: Live updates and conversation history
- **Cross-platform**: Windows, macOS, and Linux support

## Installation

### Prerequisites
- Python 3.11 or higher
- Microphone and speakers/headphones
- OpenAI API key

### System Dependencies

**Windows:**
```bash
# Install Visual C++ Build Tools for PyAudio
# Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
```

**macOS:**
```bash
brew install portaudio
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install portaudio19-dev python3-pyaudio espeak espeak-data
```

### Python Dependencies
```bash
# Option 1: Run the installation script
python install_dependencies.py

# Option 2: Install manually
pip install speechrecognition==3.14.3 pyttsx3==2.98 langdetect==1.0.9 pyaudio==0.2.14 openai==1.55.3 requests==2.32.4
```

### API Setup
1. Get OpenAI API key from https://platform.openai.com
2. Set environment variable:
   ```bash
   # Windows
   set OPENAI_API_KEY=your_api_key_here
   
   # macOS/Linux
   export OPENAI_API_KEY=your_api_key_here
   ```

## Usage

### Starting Jarvis
```bash
python main.py
```

### Voice Commands
Wake Jarvis with any of these phrases:
- **English**: "Hey Jarvis", "Hello Jarvis", "Jarvis"
- **Hindi**: "हे जार्विस", "हैलो जार्विस", "जार्विस"

### Example Commands

**Application Control:**
- "Open VS Code" / "VS Code खोलो"
- "Launch Chrome" / "क्रोम चलाओ"
- "Start GitHub Desktop"
- "Open YouTube Music"

**Web Services:**
- "Open Gmail" / "जीमेल खोलो"
- "Go to YouTube" / "यूट्यूब खोलो"
- "Search for Python tutorials" / "पायथन ट्यूटोरियल खोजो"

**System Information:**
- "What time is it?" / "समय क्या है?"
- "What's today's date?" / "आज की तारीख?"
- "Calculate 15 plus 25" / "15 और 25 जोड़ो"

**Folder Operations:**
- "Open folder in VS Code" / "फोल्डर VS Code में खोलो"

## File Structure

```
jarvis-ai/
├── main.py                 # Application entry point
├── jarvis_ai.py           # Core AI logic and coordination
├── voice_processor.py     # Speech recognition and TTS
├── openai_handler.py      # OpenAI API integration
├── system_automation.py   # System commands and app launching
├── gui_components.py      # Iron Man-themed interface
├── config.py             # Configuration settings
├── install_dependencies.py # Dependency installation script
├── assets/
│   └── jarvis_icon.svg   # Application icon
└── README.md             # This file
```

## Configuration

### Voice Settings
- **Recognition Timeout**: 1 second
- **Phrase Time Limit**: 5 seconds  
- **TTS Rate**: 160 WPM
- **TTS Volume**: 90%

### Supported Applications
- **Development**: VS Code, Cursor IDE, GitHub Desktop
- **Browsers**: Chrome, Edge, Microsoft Edge
- **Media**: YouTube, YouTube Music
- **Productivity**: Gmail, Google Classroom
- **System**: File Explorer, Control Panel, Microsoft Store

### Wake Words
- **English**: jarvis, hey jarvis, hello jarvis
- **Hindi**: जार्विस, हे जार्विस, हैलो जार्विस

## Troubleshooting

### Audio Issues
- **No microphone detected**: Check microphone permissions and connections
- **TTS not working**: Install espeak (Linux) or check system audio settings
- **PyAudio installation failed**: Install system audio development libraries

### API Issues
- **OpenAI errors**: Verify API key is set correctly and has available credits
- **Speech recognition fails**: Check internet connection (uses Google Speech API)

### Performance
- **High CPU usage**: Adjust recognition timeout in config.py
- **Slow response**: Check OpenAI API response times

## Advanced Usage

### Custom Application Paths
Edit `config.py` to add custom application paths for your system:

```python
self.APP_PATHS = {
    'windows': {
        'my_app': 'C:\\Path\\To\\MyApp.exe'
    }
}
```

### Language Extension
Add new wake words in `voice_processor.py`:

```python
self.wake_words = {
    'en': ['jarvis', 'hey jarvis', 'assistant'],
    'hi': ['जार्विस', 'सहायक']
}
```

## License

This project is open source. Created for educational and personal use.

## Credits

Inspired by Tony Stark's J.A.R.V.I.S from the Iron Man movies. Built with modern AI and voice recognition technologies.