# 🤖 JARVIS A.I. - Complete User Guide

## 📋 **Table of Contents**

1. [🎯 Overview](#-overview)
2. [🚀 Quick Start](#-quick-start)
3. [📁 Project Structure](#-project-structure)
4. [🔧 Installation](#-installation)
5. [🎤 Voice Commands](#-voice-commands)
6. [⚙️ Features](#-features)
7. [🧪 Testing](#-testing)
8. [🔧 Troubleshooting](#-troubleshooting)
9. [📚 Advanced Usage](#-advanced-usage)
10. [🔮 Future Enhancements](#-future-enhancements)

---

## 🎯 **Overview**

JARVIS A.I. is a comprehensive voice-controlled personal assistant inspired by Iron Man's JARVIS. Built with Python, it provides hands-free control over your computer and access to various services through natural voice commands.

### **🌟 Key Features:**
- **Voice Recognition**: Google Speech Recognition API
- **Text-to-Speech**: Natural voice responses
- **System Integration**: Control applications and system functions
- **Web Services**: Search, news, weather, calculations
- **Productivity Tools**: Focus mode, task management, alarms
- **Entertainment**: Games, music, media control
- **Communication**: WhatsApp messaging, translation
- **Analytics**: Focus time tracking and visualization

---

## 🚀 **Quick Start**

### **1. Prerequisites**
- Windows 10/11
- Python 3.8 or higher
- Microphone
- Internet connection
- Admin rights (for focus mode)

### **2. Installation**
```bash
# Clone or download the project
cd JARVIS-A.I

# Run the automated installer
src/utils/install_dependencies.bat


# Or manually install dependencies
pip install -r src/utils/requirements.txt
```

### **3. First Run**
```bash
# Start JARVIS
python src/core/main.py

# Enter password when prompted
# Say "Arise" to activate
# Use voice commands to interact
# Say "go to sleep" to deactivate
```

---

## 📁 **Project Structure**

```
JARVIS-A.I/
├── JARVIS_FULL_GUIDE.md          # This comprehensive guide
├── src/                           # Source code directory
│   ├── core/                      # Core application modules
│   │   ├── main.py               # Main JARVIS assistant
│   │   ├── greeting.py           # Greeting system
│   │   ├── alarm.py              # Alarm functionality
│   │   ├── intro.py              # Startup animation
│   │   ├── focus_mode.py         # Productivity focus tool
│   │   ├── focus_graph.py        # Focus analytics
│   │   ├── calendar.py           # Calendar utilities
│   │   ├── calculator.py         # Mathematical calculations
│   │   ├── search.py             # Web search functionality
│   │   ├── app_manager.py        # Application management
│   │   ├── whatsapp_sender.py    # WhatsApp messaging
│   │   ├── news_reader.py        # News reading
│   │   ├── translator.py         # Language translation
│   │   ├── game.py               # Rock Paper Scissors game
│   │   ├── keyboard.py           # Volume control
│   │   ├── installer.py          # Dependency installer
│   │   └── file.py               # File utilities
│   │
│   ├── features/                 # Extended features directory
│   │   ├── github_repo.py        # GitHub repository management
│   │   └── README.md             # Features documentation
│   │
│   ├── test/                     # Test files directory
│   │   ├── test_startup.py       # Startup and authentication tests
│   │   ├── test_github_repo.py   # GitHub feature tests
│   │   ├── test_confirmation.py  # Confirmation system tests
│   │   ├── test_jarvis.py        # Comprehensive JARVIS tests
│   │   └── README.md             # Test suite documentation
│   │
│   ├── data/                     # Data storage directory
│   │   ├── password.txt          # Access password
│   │   ├── tasks.txt             # Daily task schedule
│   │   ├── memory.txt            # Remembered information
│   │   ├── focus.txt             # Focus session times
│   │   ├── alarm_time.txt        # Alarm settings
│   │   ├── github_token.txt      # GitHub access token
│   │   └── github_username.txt   # GitHub username
│   │
│   ├── media/                    # Media files directory
│   │   ├── audio/                # Audio files
│   │   │   └── intro.mp3        # Introduction audio
│   │   └── images/               # Image files
│   │       └── intro.gif        # Introduction animation
│   │
│   ├── docs/                     # Documentation
│   │   └── commands.md           # Voice commands reference
│   │
│   └── utils/                    # Utility scripts
│       ├── install_dependencies.py # Automated installer
│       ├── requirements.txt      # Essential dependencies
│       ├── req_modules.txt       # Complete module list
│       ├── run_tests.bat         # Test runner (Windows)
│       ├── install_dependencies.bat # Installer (Windows)
│       └── README.md             # Utils documentation
```

---

## 🔧 **Installation**

### **Automated Installation (Recommended)**
```bash
# Windows - One-click installation
src/utils/install_dependencies.bat

# Or run the Python installer
python src/utils/install_dependencies.py
```

### **Manual Installation**
```bash
# Install essential modules
pip install -r src/utils/requirements.txt

# Or install complete module list
pip install -r src/utils/req_modules.txt
```

### **Required Dependencies**
- **Voice & Speech**: `pyttsx3`, `SpeechRecognition`, `PyAudio`
- **System Integration**: `pyautogui`, `pynput`, `plyer`
- **Web & Data**: `requests`, `beautifulsoup4`, `lxml`
- **Media & Audio**: `pygame`, `playsound`, `gTTS`
- **Data Visualization**: `matplotlib`, `numpy`
- **Communication**: `pywhatkit`, `googletrans`
- **Utilities**: `speedtest-cli`, `wolframalpha`, `wikipedia`, `Pillow`

---

## 🎤 **Voice Commands**

### **🚀 Getting Started**
| Command | Description |
|---------|-------------|
| `Arise` | Activate JARVIS assistant |
| `go to sleep` | Deactivate JARVIS assistant |
| `finally sleep` | Exit JARVIS completely |

### **🔐 Security & Settings**
| Command | Description |
|---------|-------------|
| `change password` | Update JARVIS access password |
| `the time` | Get current time |

### **📅 Task Management**
| Command | Description |
|---------|-------------|
| `schedule my day` | Create daily task schedule |
| `show my schedule` | Display scheduled tasks with notification |

### **🎯 Focus Mode**
| Command | Description |
|---------|-------------|
| `focus mode` | Enter productivity focus mode |
| `show my focus` | Display focus time analytics graph |

### **🌐 Web & Search**
| Command | Description |
|---------|-------------|
| `google [search term]` | Search on Google |
| `youtube [search term]` | Search and play on YouTube |
| `wikipedia [search term]` | Search Wikipedia |
| `news` | Get latest news updates |

### **💬 Communication**
| Command | Description |
|---------|-------------|
| `whatsapp` | Send WhatsApp message |
| `translate [text]` | Translate text to different languages |

### **🔗 GitHub Management**
| Command | Description |
|---------|-------------|
| `create github repository [name]` | Create new GitHub repository with voice confirmation |
| `create github repo [name]` | Create new GitHub repository with voice confirmation |
| `make github repository [name]` | Create new GitHub repository with voice confirmation |

### **🧮 Calculations**
| Command | Description |
|---------|-------------|
| `calculate [expression]` | Perform mathematical calculations |
| `calculate [plus/minus/multiply/divide]` | Basic arithmetic operations |

### **🎮 Entertainment**
| Command | Description |
|---------|-------------|
| `play a game` | Start Rock Paper Scissors game |
| `tired` | Play relaxing music |

### **🎵 Media Controls**
| Command | Description |
|---------|-------------|
| `play` | Play video/audio |
| `pause` | Pause video/audio |
| `mute` | Mute/unmute audio |
| `volume up` | Increase system volume |
| `volume down` | Decrease system volume |

### **💻 System Control**
| Command | Description |
|---------|-------------|
| `open [application]` | Launch applications (Chrome, Word, Excel, etc.) |
| `close [application]` | Close applications |
| `screenshot` | Capture screen screenshot |
| `click my photo` | Open camera application |
| `shutdown system` | Shutdown computer |

### **⏰ Time & Alarms**
| Command | Description |
|---------|-------------|
| `set an alarm` | Set alarm with time input |
| `the time` | Get current time |

### **🌤️ Information**
| Command | Description |
|---------|-------------|
| `temperature` | Get current temperature |
| `weather` | Get weather information |
| `internet speed` | Test internet upload/download speed |
| `ipl score` | Get live IPL cricket scores |

### **💾 Memory System**
| Command | Description |
|---------|-------------|
| `remember that [information]` | Store important information |
| `what do you remember` | Retrieve stored information |

### **👋 Conversation**
| Command | Description |
|---------|-------------|
| `hello` | Greet JARVIS |
| `how are you` | Ask JARVIS status |
| `i am fine` | Respond to greeting |
| `thank you` | Express gratitude |

---

## ⚙️ **Features**

### **🎤 Voice Recognition**
- **Google Speech Recognition API**: High-accuracy voice input
- **Noise Reduction**: Built-in noise filtering
- **Multiple Language Support**: English (Indian accent optimized)
- **Wake Word System**: "Arise" to activate, "go to sleep" to deactivate

### **🗣️ Text-to-Speech**
- **Natural Voice**: Human-like speech synthesis
- **Adjustable Speed**: Configurable speech rate
- **Multiple Voices**: System voice selection
- **Real-time Response**: Immediate voice feedback

### **💻 System Integration**
- **Application Control**: Open/close any application
- **System Automation**: Mouse and keyboard control
- **Screenshot Capture**: Screen capture functionality
- **Camera Control**: Photo capture capabilities
- **Volume Control**: System volume adjustment
- **System Shutdown**: Safe system shutdown

### **🌐 Web Services**
- **Google Search**: Web search with voice results
- **YouTube Integration**: Video search and playback
- **Wikipedia Search**: Knowledge base access
- **News Reading**: Latest news from various categories
- **Weather Information**: Real-time weather data
- **Internet Speed Test**: Connection speed testing

### **🧮 Mathematical Operations**
- **Wolfram Alpha Integration**: Complex calculations
- **Basic Arithmetic**: Addition, subtraction, multiplication, division
- **Scientific Calculations**: Advanced mathematical functions
- **Unit Conversions**: Various unit conversions

### **🎯 Productivity Tools**
- **Focus Mode**: Website blocking for productivity
- **Task Management**: Daily schedule creation and tracking
- **Alarm System**: Time-based alarms and reminders
- **Memory System**: Store and retrieve important information
- **Focus Analytics**: Visual graphs of productivity time

### **💬 Communication**
- **WhatsApp Integration**: Send messages via WhatsApp Web
- **Translation Services**: Multi-language translation
- **Voice Output**: Translated text with voice pronunciation

### **🔗 GitHub Management**
- **Repository Creation**: Create GitHub repositories via voice commands
- **Confirmation System**: Voice confirmation before repository creation
- **Repository Existence Check**: Automatically detect existing repositories
- **VS Code Integration**: Open repositories directly in VS Code
- **Privacy Options**: Choose between public and private repositories
- **Local Cloning**: Automatically clone repositories to local machine
- **Token Management**: Secure storage of GitHub credentials

### **🎮 Entertainment**
- **Rock Paper Scissors**: Voice-controlled game
- **Music Playback**: Audio file and YouTube music
- **Media Controls**: Play, pause, mute functionality
- **Relaxation Mode**: Automatic music selection

### **📊 Analytics & Visualization**
- **Focus Time Tracking**: Monitor productivity sessions
- **Visual Graphs**: Matplotlib-based analytics
- **Progress Reports**: Detailed focus session reports
- **Data Export**: Focus time data storage

---

## 🧪 **Testing**

### **Running Tests**
```bash
# Run comprehensive test suite
python src/utils/test_jarvis.py

# Or use the batch script (Windows)
src/utils/run_tests.bat
```

### **Test Categories**
- **Module Imports**: 17 core module tests
- **Data Files**: 7 file accessibility tests
- **Media Files**: Audio and image file validation
- **Dependencies**: 10 external library tests
- **Core Functions**: 4 main function tests
- **File Operations**: 2 read/write tests
- **System Integration**: 3 system command tests
- **Special Features**: 3 feature-specific tests

### **Expected Results**
- **100% Success Rate** for all tests
- All modules imported successfully
- All data files accessible
- All dependencies installed
- All core functions working

---

## 🔧 **Troubleshooting**

### **Common Issues**

#### **1. Voice Recognition Problems**
```bash
# Install PyAudio properly
pip install pipwin
pipwin install pyaudio

# Check microphone settings
# Ensure microphone is set as default input device
```

#### **2. Module Import Errors**
```bash
# Upgrade pip first
pip install --upgrade pip

# Install missing dependencies
python src/utils/install_dependencies.py

# Check Python version (requires 3.8+)
python --version
```

#### **3. Focus Mode Not Working**
```bash
# Run as administrator
# Right-click Command Prompt → Run as Administrator
# Then run JARVIS
```

#### **4. WhatsApp Integration Issues**
```bash
# Ensure phone number is correct in whatsapp_sender.py
# Make sure WhatsApp Web is accessible
# Check internet connection
```

#### **5. System Integration Problems**
```bash
# Install pyautogui properly
pip install pyautogui

# Grant necessary permissions
# Check antivirus software blocking
```

### **Performance Optimization**

#### **Voice Recognition**
- Speak clearly and at moderate pace
- Reduce background noise
- Use quality microphone
- Ensure stable internet connection

#### **System Performance**
- Close unnecessary applications
- Ensure sufficient RAM (4GB+ recommended)
- Use SSD for faster file operations
- Regular system maintenance

#### **Network Optimization**
- Stable internet connection for web features
- High-speed connection for video playback
- Reliable connection for real-time services

---

## 📚 **Advanced Usage**

### **Customization**

#### **1. Password Configuration**
```bash
# Edit password in src/data/password.txt
# Default password: scientificoder
```

#### **2. Focus Mode Settings**
```bash
# Modify blocked websites in src/core/focus_mode.py
# Adjust focus session duration
# Customize focus analytics
```

#### **3. Voice Settings**
```bash
# Adjust speech rate in main.py
# Change voice type in pyttsx3 settings
# Modify microphone sensitivity
```

#### **4. Application Dictionary**
```bash
# Add new applications in src/core/app_manager.py
# Customize application shortcuts
# Modify system commands
```

### **Data Management**

#### **Task Management**
- Tasks stored in `src/data/tasks.txt`
- Automatic task scheduling
- Notification system integration

#### **Memory System**
- Information stored in `src/data/memory.txt`
- Persistent data across sessions
- Easy retrieval system

#### **Focus Analytics**
- Data stored in `src/data/focus.txt`
- Visual graphs with matplotlib
- Progress tracking over time

### **API Integration**

#### **Wolfram Alpha**
```bash
# Add API key in src/core/calculator.py
# Get free API key from wolframalpha.com
```

#### **News API**
```bash
# Add API keys in src/core/news_reader.py
# Configure news categories
# Customize news sources
```

#### **Translation Services**
```bash
# Google Translate integration
# Multiple language support
# Voice pronunciation
```

---

## 🔮 **Future Enhancements**

### **Planned Features**
- **Email Management**: Send and read emails
- **Calendar Integration**: Google Calendar sync
- **Smart Home Control**: IoT device integration
- **Advanced AI**: Machine learning capabilities
- **Voice Biometrics**: User voice recognition
- **Multi-User Support**: Multiple user profiles
- **Cloud Sync**: Data synchronization
- **Mobile App**: Companion mobile application

### **Technical Improvements**
- **Performance Optimization**: Faster response times
- **Memory Management**: Reduced resource usage
- **Error Handling**: Better error recovery
- **Logging System**: Detailed activity logs
- **Backup System**: Automatic data backup
- **Update System**: Automatic updates

### **User Experience**
- **Customizable Interface**: Personalization options
- **Voice Training**: Improved recognition accuracy
- **Gesture Control**: Hand gesture recognition
- **Visual Feedback**: GUI improvements
- **Accessibility**: Enhanced accessibility features

---

## 📞 **Support & Community**

### **Getting Help**
1. **Check Documentation**: This guide and `src/docs/commands.md`
2. **Run Tests**: Use `src/utils/test_jarvis.py` to diagnose issues
3. **Check Dependencies**: Ensure all modules are installed
4. **Review Logs**: Check for error messages
5. **Community Support**: GitHub issues and discussions

### **Contributing**
- **Code Improvements**: Submit pull requests
- **Bug Reports**: Report issues on GitHub
- **Feature Requests**: Suggest new features
- **Documentation**: Help improve guides
- **Testing**: Test on different systems

### **Resources**
- **GitHub Repository**: Source code and issues
- **Documentation**: Complete guides and references
- **Test Suite**: Comprehensive testing tools
- **Installation Scripts**: Automated setup tools

---

## 📄 **License & Credits**

### **Open Source**
- **License**: MIT License
- **Contributors**: Open to community contributions
- **Code Quality**: Professional standards
- **Documentation**: Comprehensive guides

### **Technologies Used**
- **Python**: Core programming language
- **Google APIs**: Speech recognition and translation
- **Wolfram Alpha**: Mathematical calculations
- **BeautifulSoup**: Web scraping
- **Matplotlib**: Data visualization
- **PyGame**: Media playback

### **Acknowledgments**
- **Iron Man**: Inspiration for JARVIS concept
- **Open Source Community**: Various libraries and tools
- **Python Community**: Excellent documentation and support

---

## 🎉 **Conclusion**

JARVIS A.I. represents a comprehensive voice-controlled personal assistant that brings the futuristic concept of Iron Man's JARVIS to life. With its modular architecture, extensive feature set, and user-friendly interface, it provides a powerful tool for productivity, entertainment, and system control.

### **Key Achievements**
- ✅ **Comprehensive Voice Control**: 20+ voice commands
- ✅ **System Integration**: Full computer control
- ✅ **Web Services**: Search, news, weather, calculations
- ✅ **Productivity Tools**: Focus mode, task management
- ✅ **Entertainment**: Games, music, media control
- ✅ **Communication**: WhatsApp, translation services
- ✅ **Analytics**: Focus tracking and visualization
- ✅ **Professional Structure**: Clean, maintainable code
- ✅ **Testing Suite**: Comprehensive testing tools
- ✅ **Documentation**: Complete guides and references

### **Ready for Use**
JARVIS A.I. is production-ready with:
- **Robust Error Handling**: Graceful failure recovery
- **Comprehensive Testing**: 46+ test cases
- **Easy Installation**: Automated setup scripts
- **Complete Documentation**: User and developer guides
- **Modular Architecture**: Easy to extend and maintain

**Start your journey with JARVIS A.I. today and experience the future of voice-controlled computing!** 🚀

---

*JARVIS A.I. - Your Personal Voice Assistant* 🤖

*Last Updated: Project reorganization complete with comprehensive testing and documentation* 