# JARVIS A.I. - Utilities

This folder contains utility scripts for the JARVIS A.I. assistant.

## 🧪 Test Script

### `test_jarvis.py`
A comprehensive test suite that checks all features and components of JARVIS A.I.

### What it tests:

#### 🔍 **Module Imports**
- Tests if all core modules can be imported successfully
- Checks for missing files or import errors

#### 📁 **Data Files**
- Verifies all required data files exist
- Tests file accessibility and permissions

#### 🎵 **Media Files**
- Checks for audio and image files
- Validates media file integrity

#### 🎤 **Voice Recognition Setup**
- Tests speech recognition dependencies
- Verifies text-to-speech functionality

#### 💻 **System Integration**
- Tests all external library imports
- Validates system automation capabilities

#### ⚙️ **Core Functions**
- Tests main JARVIS functions
- Validates greeting, calculator, and search functions

#### 📄 **File Operations**
- Tests reading/writing to data files
- Validates file system access

#### 🌐 **Web Functionality**
- Tests internet connectivity
- Validates web scraping capabilities

#### 🖥️ **System Commands**
- Tests system command execution
- Validates OS integration

#### 🎯 **Focus Mode**
- Tests focus mode functionality
- Validates admin privileges

#### 🎮 **Game Functionality**
- Tests game module imports
- Validates entertainment features

#### ⌨️ **Keyboard Control**
- Tests volume control functions
- Validates system input/output

## 🚀 How to Run

### Method 1: Direct Python Execution
```bash
cd src/utils
python test_jarvis.py
```

### Method 2: Using Batch Script (Windows)
```bash
# From project root
src/utils/run_tests.bat
```

### Method 3: From Project Root
```bash
python src/utils/test_jarvis.py
```

## 📊 Test Output

The test script provides detailed output showing:

- ✅ **PASSED** tests with green checkmarks
- ❌ **FAILED** tests with red X marks
- 📈 **Summary statistics** (total tests, passed, failed, success rate)
- 📋 **Detailed report** of all test results

## 🔧 Troubleshooting

### Common Issues:

1. **Import Errors**: Install missing dependencies
   ```bash
   pip install pyttsx3 speech_recognition pyautogui requests beautifulsoup4 matplotlib pygame plyer pywhatkit googletrans speedtest-cli wolframalpha
   ```

2. **File Not Found**: Ensure you're running from the correct directory
   ```bash
   cd /path/to/JARVIS-A.I
   python src/utils/test_jarvis.py
   ```

3. **Permission Errors**: Run as administrator for focus mode tests
   ```bash
   # Windows: Right-click Command Prompt → Run as Administrator
   ```

## 📈 Expected Results

A fully functional JARVIS A.I. should show:
- **100% Success Rate** for all tests
- All modules imported successfully
- All data files accessible
- All dependencies installed
- All core functions working

## 🎯 Test Categories

| Category | Tests | Description |
|----------|-------|-------------|
| **Imports** | 17 | Core module imports |
| **Files** | 7 | Data and media files |
| **Dependencies** | 10 | External library imports |
| **Functions** | 4 | Core function availability |
| **Operations** | 2 | File read/write operations |
| **System** | 3 | System integration tests |
| **Features** | 3 | Special feature tests |

**Total: ~46 comprehensive tests**

## 🔮 Future Enhancements

- Voice recognition actual testing
- Real-time functionality tests
- Performance benchmarking
- Memory usage monitoring
- Network connectivity tests
- API endpoint validation

---

*JARVIS A.I. - Comprehensive Testing Suite* 🧪 