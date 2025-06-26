#!/usr/bin/env python3
"""
Installation script for Jarvis AI dependencies
Run this script to install all required packages for your local system
"""

import subprocess
import sys
import os

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✓ Successfully installed {package}")
        return True
    except subprocess.CalledProcessError:
        print(f"✗ Failed to install {package}")
        return False

def main():
    print("=== Jarvis AI Dependency Installation ===")
    print("Installing required packages for voice commands and AI functionality...\n")
    
    # Required packages
    packages = [
        "speechrecognition==3.14.3",
        "pyttsx3==2.98", 
        "langdetect==1.0.9",
        "pyaudio==0.2.14",
        "openai==1.55.3",
        "requests==2.32.4"
    ]
    
    success_count = 0
    
    for package in packages:
        if install_package(package):
            success_count += 1
    
    print(f"\n=== Installation Summary ===")
    print(f"Successfully installed: {success_count}/{len(packages)} packages")
    
    if success_count == len(packages):
        print("✓ All dependencies installed successfully!")
        print("\nNext steps:")
        print("1. Set your OpenAI API key as environment variable: OPENAI_API_KEY")
        print("2. Run: python main.py")
        print("3. Start talking to Jarvis using wake words: 'Hey Jarvis' or 'जार्विस'")
    else:
        print("✗ Some packages failed to install. Please check the errors above.")
        print("\nFor PyAudio installation issues:")
        print("- Windows: Install Visual C++ Build Tools")
        print("- macOS: brew install portaudio")
        print("- Linux: sudo apt-get install portaudio19-dev python3-pyaudio")

if __name__ == "__main__":
    main()