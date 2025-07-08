# 🤖 JARVIS AI Assistant

A powerful voice-controlled AI assistant built with Python, featuring GitHub integration, task management, and more.

## 🚀 Quick Start

### **Run JARVIS**
```bash
python main.py
```

### **Setup Configuration**
```bash
python jarvis/utils/config_setup.py
```

## 📁 Project Structure

```
JARVIS-A.I/
├── main.py                    # Main entry point
├── config.json               # Centralized configuration
├── CONFIGURATION_GUIDE.md    # Setup guide
├── JARVIS_FULL_GUIDE.md     # Complete documentation
├── .gitignore               # Security protection
└── jarvis/                  # Main application directory
    ├── core/                # Core JARVIS functionality
    │   ├── main.py         # Main JARVIS logic
    │   ├── greeting.py     # Greeting system
    │   ├── alarm.py        # Alarm functionality
    │   ├── calculator.py   # Mathematical calculations
    │   ├── search.py       # Web search functionality
    │   ├── app_manager.py  # Application management
    │   ├── whatsapp_sender.py # WhatsApp messaging
    │   ├── news_reader.py  # News reading
    │   ├── translator.py   # Language translation
    │   ├── game.py         # Rock Paper Scissors game
    │   ├── keyboard.py     # Volume control
    │   ├── focus_mode.py   # Productivity focus tool
    │   ├── focus_graph.py  # Focus analytics
    │   ├── calendar_utils.py # Calendar utilities
    │   ├── intro.py        # Startup animation
    │   ├── file.py         # File utilities
    │   └── installer.py    # Dependency installer
    │
    ├── features/           # Extended features
    │   ├── github_repo.py  # GitHub repository management
    │   ├── enhanced_voice_recognition.py # Improved voice recognition
    │   ├── advanced_ai_integration.py # Advanced AI capabilities
    │   ├── email_integration.py # Email management
    │   ├── voice_biometrics.py # Voice-based authentication
    │   ├── smart_home_control.py # Smart device control
    │   ├── cross_platform_compatibility.py # Multi-OS support
    │   └── README.md       # Features documentation
    │
    ├── utils/              # Utilities and configuration
    │   ├── config_manager.py    # Configuration management
    │   ├── config_setup.py      # Interactive setup tool
    │   ├── install_dependencies.py # Automated installer
    │   ├── requirements.txt      # Essential dependencies
    │   ├── req_modules.txt      # Complete module list
    │   ├── fix_installation.py  # Installation fixer
    │   ├── run_tests.bat        # Test runner (Windows)
    │   ├── install_dependencies.bat # Installer (Windows)
    │   └── README.md            # Utils documentation
    │
    ├── config/             # Configuration and data
    │   └── config.json     # Main configuration file
    │
    ├── docs/               # Documentation
    │   ├── commands.md     # Voice commands reference
    │   └── structure.md    # Project structure documentation
    │
    ├── media/              # Media files
    │   ├── audio/          # Audio files
    │   │   ├── intro.mp3   # Introduction audio
    │   │   ├── notification.mp3 # Notification sound
    │   │   ├── music.mp3   # Alarm music
    │   │   └── Startup2.mp3 # Startup audio
    │   └── images/         # Image files
    │       ├── intro.gif   # Introduction animation
    │       ├── ironsnap2.gif # Iron Man snap animation
    │       └── ss.jpg      # Screenshot storage
    │
    └── tests/              # Test files
        ├── test_startup.py     # Startup and authentication tests
        ├── test_github_repo.py # GitHub feature tests
        ├── test_confirmation.py # Confirmation system tests
        ├── test_jarvis.py      # Comprehensive JARVIS tests
        └── README.md           # Test suite documentation
```

## 🔧 Installation

### **Automated Installation (Recommended)**
```bash
# Windows - One-click installation
jarvis/utils/install_dependencies.bat

# Or run the Python installer
python jarvis/utils/install_dependencies.py
```

### **Manual Installation**
```bash
# Install essential modules
pip install -r jarvis/utils/requirements.txt

# Or install complete module list
pip install -r jarvis/utils/req_modules.txt
```

## ⚙️ Configuration

### **Quick Setup**
```bash
python jarvis/utils/config_setup.py
```

### **Manual Configuration**
Edit `config.json`:
```json
{
  "authentication": {
    "password": "your-password"
  },
  "github": {
    "token": "ghp_your_github_token_here",
    "username": "your-github-username"
  },
  "speech": {
    "rate": 250
  },
  "system": {
    "wake_word": "arise",
    "sleep_timeout": 4
  }
}
```

## 🎤 Voice Commands

### **Basic Commands**
- **"Arise"** - Activate JARVIS
- **"go to sleep"** - Deactivate JARVIS
- **"finally sleep"** - Exit JARVIS

### **Enhanced Voice Recognition**
- **"enable noise reduction"** - Activate noise filtering
- **"switch to offline mode"** - Use local speech processing
- **"calibrate voice recognition"** - Adjust to environment

### **Advanced AI**
- **"have a conversation about [topic]"** - Natural dialogue
- **"analyze sentiment in [text]"** - Emotion detection
- **"switch AI model to [model]"** - Change AI model

### **Voice Biometrics**
- **"enroll my voice"** - Create voice profile
- **"verify my voice"** - Authenticate by voice
- **"add new voice profile"** - Add additional profile

### **Email Integration**
- **"check my emails"** - Read recent emails
- **"send email to [contact]"** - Compose new email
- **"read email from [sender]"** - Find specific emails

### **Smart Home Control**
- **"discover devices"** - Find smart devices
- **"turn on/off [device]"** - Control smart devices
- **"set temperature to [value]"** - Adjust thermostat

### **GitHub Integration**
- **"create github repository [name]"** - Create new repository
- **"create github repo [name]"** - Create new repository
- **"make github repository [name]"** - Create new repository

### **System Control**
- **"open [application]"** - Launch applications
- **"close [application]"** - Close applications
- **"volume up/down"** - Control system volume
- **"screenshot"** - Capture screen
- **"scan code"** - Take screenshot and send to chosen AI for analysis
- **"check platform compatibility"** - Verify system compatibility
- **"system information"** - Show OS details

### **Information & Search**
- **"google [query]"** - Search Google
- **"youtube [query]"** - Search YouTube
- **"wikipedia [query]"** - Search Wikipedia
- **"news"** - Get latest news
- **"the time"** - Get current time
- **"weather"** - Get weather information

### **Productivity**
- **"focus mode"** - Enter productivity mode
- **"show my focus"** - View focus analytics
- **"schedule my day"** - Create task schedule
- **"show my schedule"** - View scheduled tasks

### **Communication**
- **"whatsapp"** - Send WhatsApp message
- **"translate [text]"** - Translate text

### **Entertainment**
- **"play a game"** - Start Rock Paper Scissors
- **"tired"** - Play relaxing music

## 🔐 Security Features

- ✅ **Centralized Configuration**: All settings in `config.json`
- ✅ **Protected by .gitignore**: Sensitive data never committed
- ✅ **Password Authentication**: Secure access control
- ✅ **Token Management**: Secure API key storage

## 🛠️ Development

### **Running Tests**
```bash
python jarvis/tests/test_startup.py
python jarvis/tests/test_github_repo.py
```

### **Configuration Management**
```python
from jarvis.utils.config_manager import config

# Get values
password = config.get_password()
speech_rate = config.get_speech_rate()

# Set values
config.set('speech.rate', 300)
config.save_config()
```

## 📚 Documentation

- **[CONFIGURATION_GUIDE.md](CONFIGURATION_GUIDE.md)** - Complete setup guide
- **[JARVIS_FULL_GUIDE.md](JARVIS_FULL_GUIDE.md)** - Comprehensive documentation
- **[jarvis/docs/](jarvis/docs/)** - Command references and structure docs

## 🎯 Key Features

- 🎤 **Voice Control**: Natural language processing
- 🔗 **GitHub Integration**: Create repositories with voice commands
- 📊 **Focus Analytics**: Track productivity sessions
- 🌐 **Web Integration**: Search, news, weather
- 💬 **Communication**: WhatsApp messaging
- 🎮 **Entertainment**: Games and music
- 🔐 **Security**: Password protection and secure config

## 🚀 Getting Started

1. **Install Dependencies**: `python jarvis/utils/install_dependencies.py`
2. **Configure JARVIS**: `python jarvis/utils/config_setup.py`
3. **Run JARVIS**: `python main.py`
4. **Say "Arise"** to activate!

---

**Built with ❤️ using Python and modern AI technologies**