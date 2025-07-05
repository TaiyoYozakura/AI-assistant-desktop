@echo off
title JARVIS AI Assistant - Quick Start
color 0A
mode con: cols=80 lines=25

echo.
echo ╔══════════════════════════════════════════════════════════════════════════╗
echo ║                                                                          ║
echo ║                        🤖 JARVIS AI ASSISTANT 🤖                        ║
echo ║                                                                          ║
echo ║                         Your Personal AI Assistant                       ║
echo ║                                                                          ║
echo ╚══════════════════════════════════════════════════════════════════════════╝
echo.
echo 🚀 Starting JARVIS (Quick Mode - No Password)...
echo.
echo 💡 Say "Arise" to wake up JARVIS
echo 💡 Try commands like:
echo    • "What's the weather?"
echo    • "Open Chrome"
echo    • "Search for Python tutorials"
echo    • "Calculate 15 times 23"
echo    • "Set an alarm for 8 AM"
echo.
echo ════════════════════════════════════════════════════════════════════════════
echo.

cd /d "%~dp0"
python main.py --skip-password

echo.
echo ════════════════════════════════════════════════════════════════════════════
echo JARVIS has been closed.
echo.
pause 