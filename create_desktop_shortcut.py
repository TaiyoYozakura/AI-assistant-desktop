#!/usr/bin/env python3
"""
Create Desktop Shortcut for JARVIS
Run this script to create a desktop shortcut
"""

import os
import sys
import subprocess
from pathlib import Path

def create_desktop_shortcut():
    """Create a desktop shortcut for JARVIS"""
    
    # Get the desktop path
    desktop = Path.home() / "Desktop"
    
    # Get the current directory (where JARVIS is installed)
    current_dir = Path.cwd()
    
    # Create the batch file content
    batch_content = f'''@echo off
title JARVIS AI Assistant
color 0A

echo.
echo ========================================
echo           JARVIS AI ASSISTANT
echo ========================================
echo.
echo Starting JARVIS...
echo.

cd /d "{current_dir}"
python main.py

echo.
echo JARVIS has been closed.
pause
'''
    
    # Create the batch file
    batch_file = desktop / "JARVIS.bat"
    with open(batch_file, 'w') as f:
        f.write(batch_content)
    
    print(f"✅ Desktop shortcut created: {batch_file}")
    
    # Create a PowerShell version too
    ps_content = f'''# JARVIS AI Assistant Launcher
Write-Host "========================================" -ForegroundColor Green
Write-Host "         JARVIS AI ASSISTANT" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

cd "{current_dir}"
python main.py

Write-Host ""
Write-Host "JARVIS has been closed." -ForegroundColor Cyan
Read-Host "Press Enter to exit"
'''
    
    ps_file = desktop / "JARVIS.ps1"
    with open(ps_file, 'w') as f:
        f.write(ps_content)
    
    print(f"✅ PowerShell launcher created: {ps_file}")
    
    # Create a Python launcher
    py_content = f'''#!/usr/bin/env python3
import os
import subprocess

print("🚀 Starting JARVIS...")
os.chdir(r"{current_dir}")
subprocess.run(['python', 'main.py'])
'''
    
    py_file = desktop / "JARVIS.py"
    with open(py_file, 'w') as f:
        f.write(py_content)
    
    print(f"✅ Python launcher created: {py_file}")
    
    print("\n🎉 Desktop shortcuts created successfully!")
    print("\nYou can now:")
    print("1. Double-click 'JARVIS.bat' on your desktop")
    print("2. Right-click 'JARVIS.ps1' and select 'Run with PowerShell'")
    print("3. Double-click 'JARVIS.py' (if Python is associated with .py files)")
    
    return True

def main():
    """Main function"""
    print("🤖 JARVIS Desktop Shortcut Creator")
    print("=" * 40)
    
    try:
        create_desktop_shortcut()
    except Exception as e:
        print(f"❌ Error creating shortcuts: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    if success:
        input("\nPress Enter to exit...")
    else:
        input("\nPress Enter to exit...")
        sys.exit(1) 