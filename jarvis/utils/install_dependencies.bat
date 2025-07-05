@echo off
echo 🤖 JARVIS A.I. - Installing Dependencies...
echo.

cd /d "%~dp0..\.."
python src/utils/install_dependencies.py

echo.
echo Installation completed! Press any key to exit...
pause >nul 