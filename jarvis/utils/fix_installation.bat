@echo off
echo 🤖 JARVIS A.I. - Installation Fix
echo.

cd /d "%~dp0..\.."
python src/utils/fix_installation.py

echo.
echo Fix completed! Press any key to exit...
pause >nul 