# JARVIS-A.I. Device & Software Requirements

## Minimum Device Requirements

### Operating System
- **Windows 10 or 11** (64-bit recommended)
- (Most features will also work on macOS/Linux, but some Windows-specific commands and overlays may not.)

### Processor
- **Intel Core i5 (8th Gen or newer)**, or **AMD Ryzen 5** (or equivalent)
- (Older CPUs will work, but voice recognition, OCR, and browser automation will be slower.)

### Memory (RAM)
- **8 GB RAM** minimum
- **16 GB RAM** recommended for smooth multitasking

### Storage
- **SSD** recommended for fast startup and file access
- At least **2 GB free disk space**

### Display
- 1366x768 minimum resolution (1920x1080 or higher recommended)

### Audio
- **Microphone** (built-in or external) for voice commands
- **Speakers or headphones** for TTS and notifications

### Internet Connection
- **Required** for:
  - API calls (Claude, Google Calendar, etc.)
  - Installing dependencies
  - YouTube Music search/playback
- **Stable broadband** recommended

---

## Software Requirements

### Python
- **Python 3.8 or newer** (3.12+ recommended)
- Add Python to PATH during installation

### Python Packages
- All listed in `requirements.txt` (install with `pip install -r requirements.txt`)
- Notable packages: `pyttsx3`, `speechrecognition`, `pyaudio`, `selenium`, `pytesseract`, `guesslang`, `spacy`, `porcupine`, `psutil`, `tkinter`, `pyautogui`, `win10toast`, `webdriver-manager`, etc.

### Other Software
- **Google Chrome** (for Selenium browser automation)
- **Tesseract OCR** (for code analysis feature)
  - Download from: [Tesseract at UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki)
  - Add Tesseract to your system PATH

### APIs/Keys
- **Claude API key** (for code analysis)
- **Google API credentials** (for calendar/email integration, if used)
- **Porcupine access key** (for wake word detection, if required)

---

## Optional/Recommended
- **NVIDIA/AMD GPU** (not required, but speeds up some tasks if using advanced AI features in the future)
- **Admin rights** (for system-level commands like shutdown, focus mode, etc.)

---

## Summary Table

| Component         | Minimum                | Recommended           |
|-------------------|-----------------------|-----------------------|
| OS                | Windows 10/11         | Windows 10/11 64-bit  |
| CPU               | Intel i5/Ryzen 5      | Newer i5/i7/Ryzen 5+  |
| RAM               | 8 GB                  | 16 GB                 |
| Storage           | 2 GB free, SSD        | SSD                   |
| Python            | 3.8+                  | 3.12+                 |
| Chrome            | Latest                | Latest                |
| Tesseract         | Installed, in PATH    | Latest, in PATH       |
| Internet          | Required              | Stable broadband      |
| Microphone        | Yes                   | Good quality          |

---

If you need help with setup, installation, or troubleshooting on your device, just ask! 