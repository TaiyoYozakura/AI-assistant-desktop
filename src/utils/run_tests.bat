@echo off
echo 🤖 JARVIS A.I. - Running Test Suite...
echo.

cd /d "%~dp0..\.."
python src/utils/test_jarvis.py

echo.
echo Test completed! Press any key to exit...
pause >nul 