#!/usr/bin/env python3
"""
Create Custom Icon for JARVIS
This script creates a custom icon file for JARVIS shortcuts
"""

import os
import sys
from pathlib import Path

def create_icon_files():
    """Create icon files for JARVIS"""
    
    # Create icons directory
    icons_dir = Path("jarvis/media/icons")
    icons_dir.mkdir(parents=True, exist_ok=True)
    
    # Create a simple text-based icon (ASCII art)
    ascii_icon = """
    ╔══════════════════════════════════════╗
    ║                                      ║
    ║           🤖 JARVIS AI 🤖            ║
    ║                                      ║
    ║         Your AI Assistant            ║
    ║                                      ║
    ╚══════════════════════════════════════╝
    """
    
    # Save ASCII icon
    with open(icons_dir / "jarvis_ascii.txt", "w", encoding="utf-8") as f:
        f.write(ascii_icon)
    
    print("✅ ASCII icon created")
    
    # Create a simple HTML icon (can be converted to .ico)
    html_icon = """<!DOCTYPE html>
<html>
<head>
    <title>JARVIS AI</title>
    <style>
        body {
            background: linear-gradient(45deg, #1a1a1a, #2b2b2b);
            color: #00ff00;
            font-family: 'Courier New', monospace;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .jarvis-icon {
            text-align: center;
            padding: 20px;
            border: 2px solid #00ff00;
            border-radius: 10px;
            background: rgba(0, 255, 0, 0.1);
        }
        .robot {
            font-size: 48px;
            margin: 10px;
        }
        .title {
            font-size: 24px;
            font-weight: bold;
            margin: 10px;
        }
        .subtitle {
            font-size: 14px;
            opacity: 0.8;
        }
    </style>
</head>
<body>
    <div class="jarvis-icon">
        <div class="robot">🤖</div>
        <div class="title">JARVIS AI</div>
        <div class="subtitle">Your AI Assistant</div>
    </div>
</body>
</html>"""
    
    # Save HTML icon
    with open(icons_dir / "jarvis_icon.html", "w", encoding="utf-8") as f:
        f.write(html_icon)
    
    print("✅ HTML icon created")
    
    return True

def create_shortcut_with_icon():
    """Create a shortcut with custom icon"""
    
    # Create VBS script to set icon
    vbs_script = '''Set WshShell = WScript.CreateObject("WScript.Shell")
Set oShellLink = WshShell.CreateShortcut(WScript.Arguments(0))
oShellLink.TargetPath = WScript.Arguments(1)
oShellLink.WorkingDirectory = WScript.Arguments(2)
oShellLink.IconLocation = WScript.Arguments(3)
oShellLink.Save
'''
    
    # Save VBS script
    with open("set_icon.vbs", "w") as f:
        f.write(vbs_script)
    
    print("✅ VBS script created for icon setting")
    
    return True

def create_jarvis_shortcut():
    """Create a JARVIS shortcut with custom properties"""
    
    # Get current directory
    current_dir = Path.cwd()
    desktop = Path.home() / "Desktop"
    
    # Create enhanced batch file with custom title and colors
    enhanced_batch = f'''@echo off
title JARVIS AI Assistant - Your Personal AI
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
echo 🚀 Starting JARVIS...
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

cd /d "{current_dir}"
python main.py

echo.
echo ════════════════════════════════════════════════════════════════════════════
echo JARVIS has been closed.
echo.
pause
'''
    
    # Save enhanced batch file
    enhanced_file = desktop / "JARVIS_Enhanced.bat"
    with open(enhanced_file, 'w', encoding='utf-8') as f:
        f.write(enhanced_batch)
    
    print(f"✅ Enhanced JARVIS shortcut created: {enhanced_file}")
    
    return True

def create_powershell_shortcut():
    """Create a PowerShell shortcut with custom icon"""
    
    desktop = Path.home() / "Desktop"
    current_dir = Path.cwd()
    
    # Create PowerShell script with custom styling
    ps_script = f'''# JARVIS AI Assistant Launcher
# Custom styled PowerShell launcher

# Set console properties
$Host.UI.RawUI.WindowTitle = "JARVIS AI Assistant - Your Personal AI"
$Host.UI.RawUI.BackgroundColor = "Black"
$Host.UI.RawUI.ForegroundColor = "Green"
Clear-Host

Write-Host "╔══════════════════════════════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║                                                                          ║" -ForegroundColor Green
Write-Host "║                        🤖 JARVIS AI ASSISTANT 🤖                        ║" -ForegroundColor Green
Write-Host "║                                                                          ║" -ForegroundColor Green
Write-Host "║                         Your Personal AI Assistant                       ║" -ForegroundColor Green
Write-Host "║                                                                          ║" -ForegroundColor Green
Write-Host "╚══════════════════════════════════════════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""

Write-Host "🚀 Starting JARVIS..." -ForegroundColor Yellow
Write-Host ""
Write-Host "💡 Say 'Arise' to wake up JARVIS" -ForegroundColor Cyan
Write-Host "💡 Try commands like:" -ForegroundColor Cyan
Write-Host "   • 'What's the weather?'" -ForegroundColor White
Write-Host "   • 'Open Chrome'" -ForegroundColor White
Write-Host "   • 'Search for Python tutorials'" -ForegroundColor White
Write-Host "   • 'Calculate 15 times 23'" -ForegroundColor White
Write-Host "   • 'Set an alarm for 8 AM'" -ForegroundColor White
Write-Host ""
Write-Host "════════════════════════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host ""

cd "{current_dir}"
python main.py

Write-Host ""
Write-Host "════════════════════════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host "JARVIS has been closed." -ForegroundColor Cyan
Write-Host ""
Read-Host "Press Enter to exit"
'''
    
    # Save PowerShell script
    ps_file = desktop / "JARVIS_Enhanced.ps1"
    with open(ps_file, 'w', encoding='utf-8') as f:
        f.write(ps_script)
    
    print(f"✅ Enhanced PowerShell shortcut created: {ps_file}")
    
    return True

def main():
    """Main function"""
    print("🎨 JARVIS Icon and Shortcut Creator")
    print("=" * 50)
    
    try:
        # Create icon files
        create_icon_files()
        
        # Create enhanced shortcuts
        create_jarvis_shortcut()
        create_powershell_shortcut()
        
        # Create VBS script for icon setting
        create_shortcut_with_icon()
        
        print("\n🎉 Enhanced JARVIS shortcuts created!")
        print("\n📁 New files created:")
        print("   • Desktop/JARVIS_Enhanced.bat - Enhanced batch file")
        print("   • Desktop/JARVIS_Enhanced.ps1 - Enhanced PowerShell")
        print("   • jarvis/media/icons/ - Icon files")
        print("   • set_icon.vbs - Icon setting script")
        
        print("\n💡 To change the icon:")
        print("   1. Download an .ico file (robot or AI themed)")
        print("   2. Right-click your shortcut → Properties")
        print("   3. Click 'Change Icon' → Browse to your .ico file")
        print("   4. Click OK to apply")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    success = main()
    if success:
        input("\nPress Enter to exit...")
    else:
        input("\nPress Enter to exit...")
        sys.exit(1) 