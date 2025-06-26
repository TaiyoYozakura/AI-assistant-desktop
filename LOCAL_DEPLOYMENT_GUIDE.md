# Jarvis AI - Local System Deployment Guide

## Overview
This guide will help you set up the Jarvis AI assistant on your local system with full audio hardware support, voice recognition, and system automation capabilities.

## System Requirements

### Hardware Requirements
- **Microphone**: Built-in or external microphone for voice commands
- **Speakers/Headphones**: For Jarvis voice responses
- **RAM**: Minimum 4GB (8GB+ recommended)
- **Storage**: 500MB free space for dependencies

### Software Requirements
- **Python**: 3.11 or higher
- **Operating System**: Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Internet Connection**: Required for OpenAI API and voice recognition

## Installation Steps

### Step 1: Download the Project
1. Download all project files to a folder (e.g., `C:\JarvisAI` or `~/JarvisAI`)
2. Ensure all files are in the same directory:
   ```
   JarvisAI/
   ├── main.py
   ├── jarvis_ai.py
   ├── voice_processor.py
   ├── openai_handler.py
   ├── system_automation.py
   ├── gui_components.py
   ├── config.py
   ├── install_dependencies.py
   ├── assets/
   │   ├── jarvis_bg.jpg
   │   └── jarvis_icon.svg
   └── README.md
   ```

### Step 2: Install Python Dependencies

**Option A: Automatic Installation (Recommended)**
```bash
cd JarvisAI
python install_dependencies.py
```

**Option B: Manual Installation**
```bash
pip install speechrecognition==3.14.3 pyttsx3==2.98 langdetect==1.0.9 pyaudio==0.2.14 openai==1.55.3 requests==2.32.4 pillow==11.2.1
```

### Step 3: Install System-Specific Audio Dependencies

**Windows:**
1. Install Visual C++ Build Tools:
   - Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - Install "C++ build tools" workload
2. If PyAudio fails, install from wheel:
   ```bash
   pip install pipwin
   pipwin install pyaudio
   ```

**macOS:**
```bash
# Install Homebrew if not already installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install audio dependencies
brew install portaudio
pip install pyaudio
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install portaudio19-dev python3-pyaudio espeak espeak-data libasound2-dev
pip install pyaudio
```

**Linux (CentOS/RHEL):**
```bash
sudo yum install portaudio-devel python3-devel alsa-lib-devel
pip install pyaudio
```

### Step 4: Set Up OpenAI API Key

1. **Get API Key:**
   - Visit: https://platform.openai.com
   - Create account or log in
   - Go to API Keys section
   - Create new secret key (starts with `sk-`)

2. **Set Environment Variable:**

   **Windows (Command Prompt):**
   ```cmd
   set OPENAI_API_KEY=sk-your_actual_api_key_here
   ```

   **Windows (PowerShell):**
   ```powershell
   $env:OPENAI_API_KEY="sk-your_actual_api_key_here"
   ```

   **macOS/Linux:**
   ```bash
   export OPENAI_API_KEY=sk-your_actual_api_key_here
   ```

3. **Permanent Setup (Optional):**
   
   **Windows:**
   - Search "Environment Variables" in Start Menu
   - Add new System Variable: `OPENAI_API_KEY` = `your_key`

   **macOS/Linux:**
   Add to ~/.bashrc or ~/.zshrc:
   ```bash
   export OPENAI_API_KEY=sk-your_actual_api_key_here
   ```

### Step 5: Configure Audio Permissions

**Windows:**
- Go to Settings > Privacy > Microphone
- Enable "Allow apps to access your microphone"
- Enable for Python/Command Prompt

**macOS:**
- Go to System Preferences > Security & Privacy > Privacy > Microphone
- Add Terminal/Python to allowed apps

**Linux:**
- Ensure user is in `audio` group:
  ```bash
  sudo usermod -a -G audio $USER
  ```
- Logout and login again

## Running Jarvis AI

### Start the Application
```bash
cd JarvisAI
python main.py
```

### First Run Setup
1. Application will calibrate microphone (takes ~2 seconds)
2. GUI will open with Iron Man interface
3. Voice recognition will start automatically
4. Say "Hey Jarvis" or "जार्विस" to activate

## Voice Commands

### Wake Words
- **English**: "Hey Jarvis", "Hello Jarvis", "Jarvis"
- **Hindi**: "हे जार्विस", "हैलो जार्विस", "जार्विस"

### Application Commands
```
"Open VS Code" / "VS Code खोलो"
"Launch Chrome" / "क्रोम चलाओ"
"Start GitHub Desktop"
"Open YouTube Music"
"Launch Cursor IDE"
"Open Microsoft Store"
"Open Control Panel"
```

### Web Commands
```
"Open Gmail" / "जीमेल खोलो"
"Go to YouTube" / "यूट्यूब खोलो"
"Open Google Classroom"
"Search for Python tutorials" / "पायथन ट्यूटोरियल खोजो"
```

### System Commands
```
"What time is it?" / "समय क्या है?"
"What's today's date?" / "आज की तारीख?"
"Open folder in VS Code" / "फोल्डर VS Code में खोलो"
"Calculate 15 plus 25" / "15 और 25 जोड़ो"
```

## Troubleshooting

### Audio Issues

**"No Default Input Device Available"**
- Check microphone is connected and working
- Verify microphone permissions
- Try different USB port (for external mics)
- Restart application

**"TTS Engine Not Working"**
- Windows: Check Windows Speech Platform is installed
- macOS: Verify system voices are available in System Preferences
- Linux: Install espeak: `sudo apt-get install espeak`

**"PyAudio Installation Failed"**
- Windows: Install Visual C++ Build Tools first
- macOS: Install portaudio with Homebrew
- Linux: Install portaudio19-dev package

### Application Issues

**"OpenAI API Error"**
- Verify API key is correct
- Check OpenAI account has credits
- Ensure internet connection is working
- API key should start with `sk-`

**"Applications Won't Launch"**
- Ensure applications are installed in standard locations
- For VS Code: Install from official website
- For Chrome: Install from official Google website
- Check application is in system PATH

**"Folder Commands Don't Work"**
- Install VS Code and add to PATH
- For Windows: Use VS Code installer with "Add to PATH" option
- For macOS/Linux: Install VS Code command line tools

### Performance Issues

**"High CPU Usage"**
- Adjust recognition timeout in config.py
- Close other resource-intensive applications
- Use text input instead of voice for testing

**"Slow Response"**
- Check internet connection speed
- Verify OpenAI API response times
- Try different OpenAI model in config

## Advanced Configuration

### Custom Application Paths
Edit `config.py` to add custom applications:

```python
self.APP_PATHS = {
    'windows': {
        'my_custom_app': 'C:\\Path\\To\\MyApp.exe',
        'another_app': 'D:\\Programs\\AnotherApp\\app.exe'
    }
}
```

### Add New Wake Words
Edit `voice_processor.py`:

```python
self.wake_words = {
    'en': ['jarvis', 'hey jarvis', 'computer', 'assistant'],
    'hi': ['जार्विस', 'सहायक', 'कंप्यूटर']
}
```

### Adjust Voice Settings
Edit `config.py`:

```python
self.TTS_RATE = 150          # Speech speed (words per minute)
self.TTS_VOLUME = 0.8        # Volume (0.0 to 1.0)
```

## Security Notes

- Never share your OpenAI API key
- API key is stored in environment variables (not in code files)
- Monitor OpenAI usage to avoid unexpected charges
- Voice data is processed by Google Speech Recognition API

## Support

### Common Solutions
1. **Restart the application** if voice recognition stops working
2. **Check microphone permissions** if voice commands aren't detected
3. **Verify internet connection** for AI responses and voice recognition
4. **Update Python packages** if experiencing compatibility issues

### Getting Help
- Check console output for error messages
- Test microphone with other applications
- Verify all dependencies are installed correctly
- Ensure Python version is 3.11 or higher

## Performance Optimization

### For Better Voice Recognition
- Use external microphone for better audio quality
- Speak clearly and at normal pace
- Reduce background noise
- Position microphone 6-12 inches from mouth

### For Better Performance
- Close unnecessary applications
- Use SSD storage for faster file access
- Ensure stable internet connection
- Keep Python and packages updated

---

**Note**: This application is designed for local deployment with full hardware access. Cloud environments like Replit may have limited audio functionality.