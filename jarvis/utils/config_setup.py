#!/usr/bin/env python3
"""
JARVIS Configuration Setup Utility
Helps users configure JARVIS settings through an interactive interface
"""

import json
import os
import sys
from config_manager import config

def print_banner():
    """Print JARVIS configuration banner"""
    print("=" * 60)
    print("🤖 JARVIS Configuration Setup")
    print("=" * 60)

def setup_github():
    """Setup GitHub configuration"""
    print("\n🔗 GitHub Configuration")
    print("-" * 30)
    
    current_token = config.get_github_token()
    current_username = config.get_github_username()
    
    print(f"Current GitHub Token: {'*' * 10 if current_token and current_token != 'YOUR_GITHUB_TOKEN_HERE' else 'Not configured'}")
    print(f"Current GitHub Username: {current_username if current_username != 'YOUR_GITHUB_USERNAME_HERE' else 'Not configured'}")
    
    choice = input("\nDo you want to configure GitHub settings? (y/n): ").lower()
    if choice == 'y':
        print("\n📝 GitHub Setup Instructions:")
        print("1. Go to GitHub.com → Settings → Developer settings → Personal access tokens")
        print("2. Generate new token with 'repo' and 'workflow' permissions")
        print("3. Copy the token (format: ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx)")
        
        token = input("\nEnter your GitHub Personal Access Token: ").strip()
        username = input("Enter your GitHub username: ").strip()
        
        if token and username:
            config.set('github.token', token)
            config.set('github.username', username)
            if config.save_config():
                print("✅ GitHub configuration saved successfully!")
            else:
                print("❌ Error saving GitHub configuration")
        else:
            print("❌ Invalid input. GitHub configuration not updated.")

def setup_speech():
    """Setup speech configuration"""
    print("\n🎤 Speech Configuration")
    print("-" * 30)
    
    current_rate = config.get_speech_rate()
    print(f"Current Speech Rate: {current_rate} WPM")
    
    choice = input("\nDo you want to change speech rate? (y/n): ").lower()
    if choice == 'y':
        try:
            new_rate = int(input("Enter new speech rate (150-300 WPM): "))
            if 150 <= new_rate <= 300:
                config.set('speech.rate', new_rate)
                if config.save_config():
                    print(f"✅ Speech rate updated to {new_rate} WPM!")
                else:
                    print("❌ Error saving speech rate")
            else:
                print("❌ Speech rate must be between 150-300 WPM")
        except ValueError:
            print("❌ Invalid input. Please enter a number.")

def setup_system():
    """Setup system configuration"""
    print("\n⚙️ System Configuration")
    print("-" * 30)
    
    current_wake_word = config.get_wake_word()
    current_timeout = config.get_sleep_timeout()
    current_attempts = config.get('authentication.max_login_attempts', 3)
    
    print(f"Current Wake Word: '{current_wake_word}'")
    print(f"Current Sleep Timeout: {current_timeout} seconds")
    print(f"Current Max Login Attempts: {current_attempts}")
    
    choice = input("\nDo you want to change system settings? (y/n): ").lower()
    if choice == 'y':
        print("\nAvailable options:")
        print("1. Change wake word")
        print("2. Change sleep timeout")
        print("3. Change max login attempts")
        
        option = input("Enter option (1-3): ").strip()
        
        if option == '1':
            new_wake_word = input("Enter new wake word: ").strip().lower()
            if new_wake_word:
                config.set('system.wake_word', new_wake_word)
                print(f"✅ Wake word updated to '{new_wake_word}'!")
        
        elif option == '2':
            try:
                new_timeout = int(input("Enter new sleep timeout (seconds): "))
                if new_timeout > 0:
                    config.set('system.sleep_timeout', new_timeout)
                    print(f"✅ Sleep timeout updated to {new_timeout} seconds!")
                else:
                    print("❌ Timeout must be greater than 0")
            except ValueError:
                print("❌ Invalid input. Please enter a number.")
        
        elif option == '3':
            try:
                new_attempts = int(input("Enter new max login attempts (1-10): "))
                if 1 <= new_attempts <= 10:
                    config.set('authentication.max_login_attempts', new_attempts)
                    print(f"✅ Max login attempts updated to {new_attempts}!")
                else:
                    print("❌ Attempts must be between 1-10")
            except ValueError:
                print("❌ Invalid input. Please enter a number.")
        
        if config.save_config():
            print("✅ System configuration saved!")
        else:
            print("❌ Error saving system configuration")

def setup_password():
    """Setup password configuration"""
    print("\n🔐 Password Configuration")
    print("-" * 30)
    
    current_password = config.get_password()
    print(f"Current Password: {'*' * len(current_password)}")
    
    choice = input("\nDo you want to change the password? (y/n): ").lower()
    if choice == 'y':
        new_password = input("Enter new password: ").strip()
        if new_password:
            config.set('authentication.password', new_password)
            if config.save_config():
                print("✅ Password updated successfully!")
            else:
                print("❌ Error saving password")
        else:
            print("❌ Password cannot be empty")

def show_current_config():
    """Show current configuration"""
    print("\n📋 Current Configuration")
    print("-" * 30)
    
    print(f"🔐 Password: {'*' * len(config.get_password())}")
    print(f"🎤 Speech Rate: {config.get_speech_rate()} WPM")
    print(f"🔔 Wake Word: '{config.get_wake_word()}'")
    print(f"⏰ Sleep Timeout: {config.get_sleep_timeout()} seconds")
    print(f"🔑 Max Login Attempts: {config.get('authentication.max_login_attempts', 3)}")
    
    github_token = config.get_github_token()
    github_username = config.get_github_username()
    
    print(f"🔗 GitHub Token: {'Configured' if github_token and github_token != 'YOUR_GITHUB_TOKEN_HERE' else 'Not configured'}")
    print(f"👤 GitHub Username: {github_username if github_username != 'YOUR_GITHUB_USERNAME_HERE' else 'Not configured'}")

def main():
    """Main configuration setup function"""
    print_banner()
    
    while True:
        print("\n📝 Configuration Options:")
        print("1. Show current configuration")
        print("2. Setup GitHub")
        print("3. Setup Speech")
        print("4. Setup System")
        print("5. Setup Password")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            show_current_config()
        elif choice == '2':
            setup_github()
        elif choice == '3':
            setup_speech()
        elif choice == '4':
            setup_system()
        elif choice == '5':
            setup_password()
        elif choice == '6':
            print("\n✅ Configuration setup complete!")
            print("You can now run JARVIS with: python jarvis/core/main.py")
            break
        else:
            print("❌ Invalid choice. Please enter 1-6.")

if __name__ == "__main__":
    main() 