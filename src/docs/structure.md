# JARVIS A.I. - Project Structure Documentation

## 📁 **Complete Project Structure**

```
JARVIS-A.I/
├── .git/                          # Git version control
├── __pycache__/                   # Python cache files
├── src/                           # Source code directory
│   ├── core/                      # Core application modules
│   │   ├── main.py               # Main JARVIS assistant (13KB, 342 lines)
│   │   ├── greeting.py           # Greeting system (554B, 25 lines)
│   │   ├── alarm.py              # Alarm functionality (1.0KB, 39 lines)
│   │   ├── intro.py              # Startup animation (779B, 32 lines)
│   │   ├── focus_mode.py         # Productivity focus tool (2.1KB, 65 lines)
│   │   ├── focus_graph.py        # Focus analytics (580B, 28 lines)
│   │   ├── calendar.py           # Calendar utilities (1.1KB, 48 lines)
│   │   ├── calculator.py         # Mathematical calculations (1.0KB, 42 lines)
│   │   ├── search.py             # Web search functionality (4.3KB, 143 lines)
│   │   ├── app_manager.py        # Application management (2.2KB, 77 lines)
│   │   ├── whatsapp_sender.py    # WhatsApp messaging (1.4KB, 51 lines)
│   │   ├── news_reader.py        # News reading (1.6KB, 58 lines)
│   │   ├── translator.py         # Language translation (1.6KB, 61 lines)
│   │   ├── game.py               # Rock Paper Scissors game (2.7KB, 87 lines)
│   │   ├── keyboard.py           # Volume control (413B, 18 lines)
│   │   ├── installer.py          # Dependency installer (51B, 5 lines)
│   │   └── file.py               # File utilities (92B, 5 lines)
│   │
│   ├── data/                     # Data storage directory
│   │   ├── password.txt          # Access password (14B, 1 line)
│   │   ├── tasks.txt             # Daily task schedule (46B, 3 lines)
│   │   ├── memory.txt            # Remembered information (50B, 1 line)
│   │   ├── focus.txt             # Focus session times (2.0B, 1 line)
│   │   └── alarm_time.txt        # Alarm settings (0.0B, 0 lines)
│   │
│   ├── media/                    # Media files directory
│   │   ├── audio/                # Audio files
│   │   │   └── intro.mp3        # Introduction audio (128KB, 444 lines)
│   │   └── images/               # Image files
│   │       └── intro.gif        # Introduction animation (1.3MB)
│   │
│   ├── docs/                     # Documentation directory
│   │   ├── commands.md           # Voice commands reference (4.8KB, 207 lines)
│   │   └── JARVIS_FULL_GUIDE.md # Complete user guide (5.0KB, 207 lines)
│   │
│   ├── utils/                    # Utility scripts (ready for future use)
│   └── features/                 # Feature modules (ready for future use)
│
└── structure.md                   # This file - Project structure documentation
```

---

## 🎯 **Module Descriptions**

### **Core Application Modules (`src/core/`)**

| Module | Purpose | Key Features |
|--------|---------|--------------|
| `main.py` | **Main JARVIS Assistant** | Voice recognition, command processing, system integration |
| `greeting.py` | **Greeting System** | Time-based greetings, user interaction |
| `alarm.py` | **Alarm Functionality** | Set alarms, time-based notifications |
| `intro.py` | **Startup Animation** | GIF animation with audio during startup |
| `focus_mode.py` | **Productivity Focus** | Website blocking, time tracking, focus sessions |
| `focus_graph.py` | **Focus Analytics** | Visual graphs of focus time, matplotlib integration |
| `calendar.py` | **Calendar Utilities** | Date/time calculations, scheduling helpers |
| `calculator.py` | **Mathematical Operations** | Wolfram Alpha integration, complex calculations |
| `search.py` | **Web Search** | Google, YouTube, Wikipedia search functionality |
| `app_manager.py` | **Application Management** | Open/close applications, system control |
| `whatsapp_sender.py` | **WhatsApp Integration** | Send messages via WhatsApp Web |
| `news_reader.py` | **News Reading** | Latest news from various categories |
| `translator.py` | **Language Translation** | Google Translate with voice output |
| `game.py` | **Entertainment** | Rock Paper Scissors voice game |
| `keyboard.py` | **Volume Control** | System volume adjustment |
| `installer.py` | **Dependency Management** | Install required packages |
| `file.py` | **File Utilities** | File operations and management |

---

## 📊 **Data Storage (`src/data/`)**

| File | Purpose | Content |
|------|---------|---------|
| `password.txt` | **Access Control** | JARVIS login password |
| `tasks.txt` | **Task Management** | Daily scheduled tasks |
| `memory.txt` | **Memory System** | User-remembered information |
| `focus.txt` | **Focus Tracking** | Focus session duration data |
| `alarm_time.txt` | **Alarm Settings** | Alarm time configurations |

---

## 🎵 **Media Files (`src/media/`)**

### **Audio Files (`src/media/audio/`)**
- `intro.mp3` - Introduction audio for startup

### **Image Files (`src/media/images/`)**
- `intro.gif` - Startup animation (Iron Man themed)

---

## 📚 **Documentation (`src/docs/`)**

| File | Purpose |
|------|---------|
| `commands.md` | Complete voice commands reference |
| `JARVIS_FULL_GUIDE.md` | Comprehensive user guide |

---

## 🔧 **Technical Architecture**

### **Core Features:**
- **Voice Recognition**: Google Speech Recognition API
- **Text-to-Speech**: pyttsx3 for voice responses
- **System Integration**: pyautogui for system control
- **Web Scraping**: BeautifulSoup for data extraction
- **Data Visualization**: matplotlib for focus analytics
- **Media Playback**: pygame for audio/video control

### **Dependencies:**
- `pyttsx3` - Text-to-speech
- `speech_recognition` - Voice recognition
- `pyautogui` - System automation
- `requests` - HTTP requests
- `beautifulsoup4` - Web scraping
- `matplotlib` - Data visualization
- `pygame` - Media playback
- `plyer` - Desktop notifications
- `pywhatkit` - WhatsApp integration
- `googletrans` - Translation services

---

## 🚀 **Usage Flow**

1. **Start**: Run `src/core/main.py`
2. **Authenticate**: Enter password from `src/data/password.txt`
3. **Activate**: Say "wake up" to start JARVIS
4. **Interact**: Use voice commands (see `src/docs/commands.md`)
5. **Deactivate**: Say "go to sleep" to stop

---

## 📈 **Project Statistics**

- **Total Files**: 25+ files
- **Total Size**: ~150KB (excluding media)
- **Lines of Code**: ~1,500+ lines
- **Modules**: 17 core modules
- **Features**: 20+ voice commands
- **Media Files**: 2 files (audio + image)

---

## 🎨 **Design Principles**

1. **Modular Architecture**: Each feature in separate module
2. **Clear Naming**: Descriptive file and function names
3. **Organized Structure**: Logical directory separation
4. **Documentation**: Comprehensive guides and references
5. **Scalability**: Ready for future feature additions

---

## 🔮 **Future Expansion**

### **Ready Directories:**
- `src/utils/` - For utility scripts
- `src/features/` - For new feature modules

### **Potential Additions:**
- Email management
- Calendar integration
- Smart home control
- Weather forecasting
- Music streaming
- Video calling
- File management
- System monitoring

---

*JARVIS A.I. - Your Personal Voice Assistant* 🤖

*Last Updated: Project reorganization complete with clean structure and updated file references.* 