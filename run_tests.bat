@echo off
echo 🤖 JARVIS Test Runner
echo ====================

echo.
echo 📋 Available Tests:
echo 1. Quick Test (Basic functionality)
echo 2. Full Test Suite (Comprehensive testing)
echo 3. Configuration Test (Settings only)
echo 4. Dependency Test (Packages only)

echo.
set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" (
    echo.
    echo 🔧 Running Quick Test...
    python test_jarvis.py
) else if "%choice%"=="2" (
    echo.
    echo 🔧 Running Full Test Suite...
    python jarvis/tests/auto_test_suite.py
) else if "%choice%"=="3" (
    echo.
    echo ⚙️ Testing Configuration...
    python -c "from jarvis.utils.config_manager import config; print('✅ Config loaded:', config.get_password() and config.get_speech_rate())"
) else if "%choice%"=="4" (
    echo.
    echo 📦 Testing Dependencies...
    python -c "import pyttsx3, speech_recognition, pyautogui, requests; print('✅ Core dependencies available')"
) else (
    echo ❌ Invalid choice. Please run the script again.
)

echo.
echo 🎯 Test completed!
pause 