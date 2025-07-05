# 🧪 JARVIS Testing Guide

This guide explains how to test all JARVIS features automatically and manually.

## 🚀 Quick Start

### **Run Quick Test**
```bash
python test_jarvis.py
```

### **Run Full Test Suite**
```bash
python jarvis/tests/auto_test_suite.py
```

### **Windows Users**
```bash
run_tests.bat
```

## 📋 Available Test Methods

### **1. Quick Test (`test_jarvis.py`)**
Fast test for basic functionality:
- ✅ File structure validation
- ✅ Dependency checking
- ✅ Configuration testing
- ✅ Module import testing

### **2. Full Test Suite (`auto_test_suite.py`)**
Comprehensive testing of all features:
- ✅ Configuration system
- ✅ Speech synthesis
- ✅ Voice recognition
- ✅ GitHub integration
- ✅ Calculator functionality
- ✅ Search features
- ✅ App management
- ✅ Focus mode
- ✅ Media controls
- ✅ WhatsApp integration
- ✅ Translation
- ✅ News reader
- ✅ Game functionality
- ✅ Alarm system
- ✅ File operations

### **3. Individual Feature Tests**
Test specific features:
```bash
# Test startup
python jarvis/tests/test_startup.py

# Test GitHub integration
python jarvis/tests/test_github_repo.py

# Test confirmation system
python jarvis/tests/test_confirmation.py

# Test comprehensive functionality
python jarvis/tests/test_jarvis.py
```

## 🔧 Test Categories

### **Configuration Tests**
```python
# Test config loading
from jarvis.utils.config_manager import config
password = config.get_password()
speech_rate = config.get_speech_rate()
wake_word = config.get_wake_word()
```

### **Speech Tests**
```python
# Test speech synthesis
import pyttsx3
engine = pyttsx3.init("sapi5")
engine.say("Test successful")
engine.runAndWait()
```

### **Voice Recognition Tests**
```python
# Test voice recognition
import speech_recognition
r = speech_recognition.Recognizer()
# Note: Requires microphone for full testing
```

### **GitHub Integration Tests**
```python
# Test GitHub functionality
from jarvis.features.github_repo import GitHubRepoManager
manager = GitHubRepoManager()
# Tests repository name extraction and API connectivity
```

### **Calculator Tests**
```python
# Test calculator
from jarvis.core.calculator import Calc
Calc("2+2")  # Should speak the result
```

### **Search Tests**
```python
# Test search functionality
from jarvis.core.search import searchGoogle, searchYoutube
# Tests web search capabilities
```

### **App Management Tests**
```python
# Test app management
from jarvis.core.app_manager import openappweb, closeappweb
# Tests system control capabilities
```

### **Focus Mode Tests**
```python
# Test focus mode
from jarvis.core.focus_mode import focus_mode
from jarvis.core.focus_graph import focus_graph
# Tests productivity features
```

### **Media Control Tests**
```python
# Test media controls
from jarvis.core.keyboard import volumeup, volumedown
# Tests system volume control
```

### **WhatsApp Tests**
```python
# Test WhatsApp integration
from jarvis.core.whatsapp_sender import sendMessage
# Tests messaging capabilities
```

### **Translation Tests**
```python
# Test translation
from jarvis.core.translator import translategl
# Tests language translation
```

### **News Reader Tests**
```python
# Test news reader
from jarvis.core.news_reader import latestnews
# Tests news fetching
```

### **Game Tests**
```python
# Test game functionality
from jarvis.core.game import game_play
# Tests entertainment features
```

### **Alarm Tests**
```python
# Test alarm system
from jarvis.core.alarm import alarm
# Tests time-based features
```

## 📊 Test Results

### **Quick Test Output**
```
🤖 JARVIS Quick Test Suite
========================================

🔍 Running: File Structure
✅ jarvis/core/main.py
✅ jarvis/utils/config_manager.py
✅ jarvis/features/github_repo.py
✅ jarvis/config/config.json
✅ jarvis/tests/test_startup.py

🔍 Running: Dependencies
✅ pyttsx3: Speech synthesis
✅ speech_recognition: Voice recognition
✅ pyautogui: System control
✅ requests: Web requests
✅ beautifulsoup4: Web scraping
✅ pywhatkit: WhatsApp integration
✅ googletrans: Translation
✅ matplotlib: Focus analytics
✅ pynput: Media controls

🔍 Running: Configuration
✅ Configuration: All settings accessible

🔍 Running: Module Imports
✅ Configuration: Import successful
✅ Main Core: Import successful
✅ GitHub Integration: Import successful
✅ Speech: Import successful
✅ Calculator: Import successful
✅ Search: Import successful
✅ App Manager: Import successful
✅ Focus Mode: Import successful
✅ Media Controls: Import successful
✅ WhatsApp: Import successful
✅ Translation: Import successful
✅ News Reader: Import successful
✅ Game: Import successful
✅ Alarm: Import successful

========================================
📊 TEST SUMMARY
========================================
✅ PASS File Structure
✅ PASS Dependencies
✅ PASS Configuration
✅ PASS Module Imports

🎯 Overall: 4/4 tests passed
🎉 All tests passed! JARVIS is ready to use.

🚀 To start JARVIS, run: python main.py
```

### **Full Test Suite Output**
```
🤖 JARVIS Automated Test Suite
==================================================
Started at: 2024-01-15 14:30:25

🔧 Testing Configuration System...
✅ Config Loading: Configuration loaded successfully
✅ Config Saving: Configuration saved successfully

🎤 Testing Speech System...
✅ Speech Synthesis: Speech engine working correctly

🎙️ Testing Voice Recognition...
✅ Voice Recognition: Speech recognizer initialized successfully

🔗 Testing GitHub Integration...
⚠️ GitHub Token: GitHub token not configured (expected for testing)
⚠️ GitHub Username: GitHub username not configured (expected for testing)
✅ Repo Name Extraction: 'create github repository my test app': Extracted: my_test_app
✅ Repo Name Extraction: 'make github repo calculator': Extracted: calculator
✅ Repo Name Extraction: 'create github repository python web app': Extracted: python_web_app

🧮 Testing Calculator...
✅ Calculator: 2+2: Calculation executed without error
✅ Calculator: 10-5: Calculation executed without error
✅ Calculator: 3*4: Calculation executed without error
✅ Calculator: 15/3: Calculation executed without error

🔍 Testing Search Functionality...
✅ Search Imports: Search functions imported successfully
✅ Web Search Dependencies: Web search dependencies available

💻 Testing App Manager...
✅ App Manager Imports: App manager functions imported successfully
✅ PyAutoGUI: PyAutoGUI available for app control

🎯 Testing Focus Mode...
✅ Focus Mode Imports: Focus mode functions imported successfully
✅ Focus Graph Dependencies: Matplotlib available for focus analytics

🎵 Testing Media Controls...
✅ Media Control Imports: Media control functions imported successfully
✅ Media Control Dependencies: Pynput available for volume control

💬 Testing WhatsApp Integration...
✅ WhatsApp Import: WhatsApp function imported successfully
✅ WhatsApp Dependencies: PyWhatKit available for WhatsApp integration

🌐 Testing Translation...
✅ Translation Import: Translation function imported successfully
✅ Translation Dependencies: Googletrans available for translation

📰 Testing News Reader...
✅ News Reader Import: News reader function imported successfully
✅ News Reader Dependencies: Requests available for news fetching

🎮 Testing Game...
✅ Game Import: Game function imported successfully

⏰ Testing Alarm...
✅ Alarm Import: Alarm function imported successfully

📁 Testing File Operations...
✅ Config File Read: Configuration file readable
✅ Config Directory: Configuration directory exists

==================================================
📊 TEST SUMMARY
==================================================
✅ Passed: 15
❌ Failed: 0
⚠️  Warnings: 2
📈 Total: 15

🎯 Success Rate: 100.0%
📄 Results saved to: jarvis/tests/test_results.json
```

## 🛠️ Troubleshooting

### **Common Test Failures**

#### **Import Errors**
```bash
# Solution: Install missing dependencies
python jarvis/utils/install_dependencies.py
```

#### **Configuration Errors**
```bash
# Solution: Run configuration setup
python jarvis/utils/config_setup.py
```

#### **Speech Recognition Errors**
```bash
# Solution: Check microphone permissions
# Windows: Settings > Privacy > Microphone
# Linux: Check audio device permissions
```

#### **GitHub Integration Errors**
```bash
# Solution: Configure GitHub credentials
python jarvis/utils/config_setup.py
# Choose option 2: Setup GitHub
```

### **Test-Specific Issues**

#### **Speech Tests Failing**
- Check if microphone is connected and working
- Verify speech recognition permissions
- Test with: `python -c "import speech_recognition; print('✅ Speech recognition available')"`

#### **GitHub Tests Failing**
- Configure GitHub token in config.json
- Ensure token has correct permissions (repo, workflow)
- Test with: `python -c "from jarvis.features.github_repo import GitHubRepoManager; print('✅ GitHub integration available')"`

#### **Media Control Tests Failing**
- Install pynput: `pip install pynput`
- Check system permissions for media control
- Test with: `python -c "from pynput.keyboard import Key; print('✅ Media controls available')"`

## 📈 Continuous Testing

### **Automated Testing Script**
Create a script to run tests regularly:

```bash
#!/bin/bash
# daily_test.sh
echo "Running daily JARVIS tests..."
python test_jarvis.py > test_results.log 2>&1
if [ $? -eq 0 ]; then
    echo "✅ All tests passed"
else
    echo "❌ Some tests failed"
    cat test_results.log
fi
```

### **Scheduled Testing (Windows)**
```batch
@echo off
REM daily_test.bat
echo Running daily JARVIS tests...
python test_jarvis.py > test_results.log 2>&1
if %errorlevel% equ 0 (
    echo ✅ All tests passed
) else (
    echo ❌ Some tests failed
    type test_results.log
)
```

## 🎯 Best Practices

### **Before Testing**
1. ✅ Install all dependencies
2. ✅ Configure JARVIS settings
3. ✅ Check microphone permissions
4. ✅ Ensure stable internet connection

### **During Testing**
1. ✅ Run tests in quiet environment
2. ✅ Have microphone ready for voice tests
3. ✅ Check test output for specific errors
4. ✅ Save test results for comparison

### **After Testing**
1. ✅ Review test results
2. ✅ Fix any failed tests
3. ✅ Update configuration if needed
4. ✅ Document any issues found

## 📊 Test Metrics

### **Success Criteria**
- ✅ All core modules import successfully
- ✅ Configuration system works correctly
- ✅ Speech synthesis and recognition functional
- ✅ All feature modules load without errors
- ✅ File operations work as expected

### **Performance Metrics**
- ⏱️ Test execution time: < 30 seconds
- 📊 Success rate: > 95%
- 🔧 Error rate: < 5%
- 📈 Coverage: All major features tested

---

**Ready to test JARVIS?** Run `python test_jarvis.py` to get started! 🚀 