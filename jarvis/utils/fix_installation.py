#!/usr/bin/env python3
"""
JARVIS A.I. - Installation Fix Script
Fixes common installation issues
"""

import subprocess
import sys

def fix_setuptools():
    """Fix setuptools issues"""
    print("🔧 Fixing setuptools...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "setuptools", "wheel"])
        print("✅ setuptools fixed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to fix setuptools")
        return False

def install_basic_modules():
    """Install basic modules without problematic ones"""
    print("📦 Installing basic modules...")
    
    basic_modules = [
        "pyttsx3",
        "SpeechRecognition", 
        "pyautogui",
        "requests",
        "beautifulsoup4",
        "pygame",
        "plyer",
        "matplotlib",
        "numpy",
        "pywhatkit",
        "googletrans",
        "speedtest-cli",
        "wikipedia",
        "Pillow"
    ]
    
    success_count = 0
    for module in basic_modules:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", module])
            print(f"✅ {module} - PASSED")
            success_count += 1
        except subprocess.CalledProcessError:
            print(f"❌ {module} - FAILED")
    
    print(f"\n📊 Results: {success_count}/{len(basic_modules)} modules installed successfully")
    return success_count == len(basic_modules)

def main():
    print("🤖 JARVIS A.I. - Installation Fix")
    print("="*40)
    
    # Fix setuptools first
    if fix_setuptools():
        print("\n✅ setuptools fixed, proceeding with module installation...")
        
        # Install basic modules
        if install_basic_modules():
            print("\n🎉 All basic modules installed successfully!")
            print("JARVIS A.I. should work with core features.")
        else:
            print("\n⚠️ Some modules failed to install.")
            print("Try running the full installer: python jarvis/utils/install_dependencies.py")
    else:
        print("\n❌ Could not fix setuptools. Please try:")
        print("1. Upgrade pip: python -m pip install --upgrade pip")
        print("2. Install setuptools manually: pip install setuptools wheel")
        print("3. Run the installer again")

if __name__ == "__main__":
    main() 