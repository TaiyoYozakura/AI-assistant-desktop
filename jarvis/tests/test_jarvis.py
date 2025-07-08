#!/usr/bin/env python3
"""
JARVIS A.I. - Comprehensive Test Suite
Tests all features and modules of the JARVIS assistant
"""

import sys
import os
import time
import datetime
import subprocess
import importlib.util
from pathlib import Path

# Add the core directory to the path so we can import modules
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'core'))

class JarvisTester:
    def __init__(self):
        self.results = {}
        self.core_path = Path(__file__).parent.parent / 'core'
        self.data_path = Path(__file__).parent.parent / 'data'
        self.media_path = Path(__file__).parent.parent / 'media'
        
    def test_imports(self):
        """Test if all core modules can be imported"""
        print("🔍 Testing Module Imports...")
        
        modules_to_test = [
            'main', 'greeting', 'alarm', 'intro', 'focus_mode', 
            'focus_graph', 'calendar', 'calculator', 'search', 
            'app_manager', 'whatsapp_sender', 'news_reader', 
            'translator', 'game', 'keyboard', 'installer', 'file',
            'code_scanner'
        ]
        
        for module in modules_to_test:
            try:
                spec = importlib.util.spec_from_file_location(
                    module, self.core_path / f"{module}.py"
                )
                if spec and spec.loader:
                    module_obj = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module_obj)
                    self.results[f"Import {module}"] = "PASSED"
                    print(f"  ✅ {module}.py - PASSED")
                else:
                    self.results[f"Import {module}"] = "FAILED"
                    print(f"  ❌ {module}.py - FAILED (File not found)")
            except Exception as e:
                self.results[f"Import {module}"] = "FAILED"
                print(f"  ❌ {module}.py - FAILED ({str(e)})")
    
    def test_data_files(self):
        """Test if all required data files exist"""
        print("\n📁 Testing Data Files...")
        
        data_files = [
            'password.txt', 'tasks.txt', 'memory.txt', 
            'focus.txt', 'alarm_time.txt'
        ]
        
        for file in data_files:
            file_path = self.data_path / file
            if file_path.exists():
                self.results[f"Data file {file}"] = "PASSED"
                print(f"  ✅ {file} - PASSED")
            else:
                self.results[f"Data file {file}"] = "FAILED"
                print(f"  ❌ {file} - FAILED (File not found)")
    
    def test_media_files(self):
        """Test if media files exist"""
        print("\n🎵 Testing Media Files...")
        
        media_files = [
            ('audio', 'intro.mp3'),
            ('images', 'intro.gif')
        ]
        
        for folder, file in media_files:
            file_path = self.media_path / folder / file
            if file_path.exists():
                self.results[f"Media file {file}"] = "PASSED"
                print(f"  ✅ {file} - PASSED")
            else:
                self.results[f"Media file {file}"] = "FAILED"
                print(f"  ❌ {file} - FAILED (File not found)")
    
    def test_voice_recognition_setup(self):
        """Test voice recognition dependencies"""
        print("\n🎤 Testing Voice Recognition Setup...")
        
        try:
            import speech_recognition
            self.results["Voice Recognition Import"] = "PASSED"
            print("  ✅ speech_recognition - PASSED")
        except ImportError:
            self.results["Voice Recognition Import"] = "FAILED"
            print("  ❌ speech_recognition - FAILED (Not installed)")
        
        try:
            import pyttsx3
            self.results["Text-to-Speech Import"] = "PASSED"
            print("  ✅ pyttsx3 - PASSED")
        except ImportError:
            self.results["Text-to-Speech Import"] = "FAILED"
            print("  ❌ pyttsx3 - FAILED (Not installed)")
    
    def test_system_integration(self):
        """Test system integration modules"""
        print("\n💻 Testing System Integration...")
        
        modules_to_test = [
            ('pyautogui', 'System Automation'),
            ('pygame', 'Media Playback'),
            ('requests', 'HTTP Requests'),
            ('beautifulsoup4', 'Web Scraping'),
            ('matplotlib', 'Data Visualization'),
            ('plyer', 'Desktop Notifications'),
            ('pywhatkit', 'WhatsApp Integration'),
            ('googletrans', 'Translation Services'),
            ('speedtest', 'Internet Speed Test'),
            ('wolframalpha', 'Mathematical Calculations')
        ]
        
        for module, description in modules_to_test:
            try:
                __import__(module)
                self.results[f"{description} ({module})"] = "PASSED"
                print(f"  ✅ {module} - PASSED")
            except ImportError:
                self.results[f"{description} ({module})"] = "FAILED"
                print(f"  ❌ {module} - FAILED (Not installed)")
    
    def test_core_functions(self):
        """Test core function availability"""
        print("\n⚙️ Testing Core Functions...")
        
        # Test main functions from different modules
        try:
            from main import speak, takeCommand
            self.results["Main Functions (speak, takeCommand)"] = "PASSED"
            print("  ✅ Main functions - PASSED")
        except Exception as e:
            self.results["Main Functions (speak, takeCommand)"] = "FAILED"
            print(f"  ❌ Main functions - FAILED ({str(e)})")
        
        try:
            from greeting import greetMe
            self.results["Greeting Function"] = "PASSED"
            print("  ✅ Greeting function - PASSED")
        except Exception as e:
            self.results["Greeting Function"] = "FAILED"
            print(f"  ❌ Greeting function - FAILED ({str(e)})")
        
        try:
            from calculator import Calc, WolfRamAlpha
            self.results["Calculator Functions"] = "PASSED"
            print("  ✅ Calculator functions - PASSED")
        except Exception as e:
            self.results["Calculator Functions"] = "FAILED"
            print(f"  ❌ Calculator functions - FAILED ({str(e)})")
        
        try:
            from search import searchGoogle, searchYoutube, searchWikipedia
            self.results["Search Functions"] = "PASSED"
            print("  ✅ Search functions - PASSED")
        except Exception as e:
            self.results["Search Functions"] = "FAILED"
            print(f"  ❌ Search functions - FAILED ({str(e)})")
    
    def test_file_operations(self):
        """Test file read/write operations"""
        print("\n📄 Testing File Operations...")
        
        # Test reading password file
        try:
            password_file = self.data_path / 'password.txt'
            if password_file.exists():
                with open(password_file, 'r') as f:
                    password = f.read().strip()
                if password:
                    self.results["Password File Read"] = "PASSED"
                    print("  ✅ Password file read - PASSED")
                else:
                    self.results["Password File Read"] = "FAILED"
                    print("  ❌ Password file read - FAILED (Empty file)")
            else:
                self.results["Password File Read"] = "FAILED"
                print("  ❌ Password file read - FAILED (File not found)")
        except Exception as e:
            self.results["Password File Read"] = "FAILED"
            print(f"  ❌ Password file read - FAILED ({str(e)})")
        
        # Test writing to memory file
        try:
            memory_file = self.data_path / 'memory.txt'
            test_message = f"Test message at {datetime.datetime.now()}"
            with open(memory_file, 'a') as f:
                f.write(f"\n{test_message}")
            self.results["Memory File Write"] = "PASSED"
            print("  ✅ Memory file write - PASSED")
        except Exception as e:
            self.results["Memory File Write"] = "FAILED"
            print(f"  ❌ Memory file write - FAILED ({str(e)})")
    
    def test_web_functionality(self):
        """Test web-related functionality"""
        print("\n🌐 Testing Web Functionality...")
        
        try:
            import requests
            response = requests.get("https://www.google.com", timeout=5)
            if response.status_code == 200:
                self.results["Internet Connectivity"] = "PASSED"
                print("  ✅ Internet connectivity - PASSED")
            else:
                self.results["Internet Connectivity"] = "FAILED"
                print("  ❌ Internet connectivity - FAILED")
        except Exception as e:
            self.results["Internet Connectivity"] = "FAILED"
            print(f"  ❌ Internet connectivity - FAILED ({str(e)})")
    
    def test_system_commands(self):
        """Test system command execution"""
        print("\n🖥️ Testing System Commands...")
        
        try:
            # Test if we can execute basic system commands
            result = subprocess.run(['echo', 'test'], capture_output=True, text=True)
            if result.returncode == 0:
                self.results["System Command Execution"] = "PASSED"
                print("  ✅ System command execution - PASSED")
            else:
                self.results["System Command Execution"] = "FAILED"
                print("  ❌ System command execution - FAILED")
        except Exception as e:
            self.results["System Command Execution"] = "FAILED"
            print(f"  ❌ System command execution - FAILED ({str(e)})")
    
    def test_focus_mode(self):
        """Test focus mode functionality"""
        print("\n🎯 Testing Focus Mode...")
        
        try:
            from focus_mode import is_admin
            # Test admin check function
            admin_status = is_admin()
            self.results["Focus Mode Admin Check"] = "PASSED"
            print(f"  ✅ Focus mode admin check - PASSED (Admin: {admin_status})")
        except Exception as e:
            self.results["Focus Mode Admin Check"] = "FAILED"
            print(f"  ❌ Focus mode admin check - FAILED ({str(e)})")
    
    def test_game_functionality(self):
        """Test game module functionality"""
        print("\n🎮 Testing Game Functionality...")
        
        try:
            from game import game_play
            self.results["Game Module Import"] = "PASSED"
            print("  ✅ Game module import - PASSED")
        except Exception as e:
            self.results["Game Module Import"] = "FAILED"
            print(f"  ❌ Game module import - FAILED ({str(e)})")
    
    def test_keyboard_control(self):
        """Test keyboard control functionality"""
        print("\n⌨️ Testing Keyboard Control...")
        
        try:
            from keyboard import volumeup, volumedown
            self.results["Keyboard Control Functions"] = "PASSED"
            print("  ✅ Keyboard control functions - PASSED")
        except Exception as e:
            self.results["Keyboard Control Functions"] = "FAILED"
            print(f"  ❌ Keyboard control functions - FAILED ({str(e)})")
    
    def test_code_scanner(self):
        """Test code scanner functionality"""
        print("\n🔍 Testing Code Scanner...")
        
        try:
            from features.code_scanner import CodeScanner
            scanner = CodeScanner()
            
            # Test screenshot directory exists
            if os.path.exists(scanner.screenshot_dir):
                self.results["Code Scanner Directory"] = "PASSED"
                print("  ✅ Screenshot directory - PASSED")
            else:
                self.results["Code Scanner Directory"] = "FAILED"
                print("  ❌ Screenshot directory - FAILED (Directory not found)")
            
            # Test API key loading
            if scanner.api_key:
                self.results["Code Scanner API Key"] = "PASSED"
                print("  ✅ API key loading - PASSED")
            else:
                self.results["Code Scanner API Key"] = "FAILED"
                print("  ❌ API key loading - FAILED (API key not found)")
            
            # Test screenshot functionality
            try:
                import pyautogui
                self.results["Screenshot Capability"] = "PASSED"
                print("  ✅ Screenshot capability - PASSED")
            except Exception as e:
                self.results["Screenshot Capability"] = "FAILED"
                print(f"  ❌ Screenshot capability - FAILED ({str(e)})")
            
        except Exception as e:
            self.results["Code Scanner Module"] = "FAILED"
            print(f"  ❌ Code scanner module - FAILED ({str(e)})")
    
    def generate_report(self):
        """Generate comprehensive test report"""
        print("\n" + "="*60)
        print("📊 JARVIS A.I. - COMPREHENSIVE TEST REPORT")
        print("="*60)
        
        total_tests = len(self.results)
        passed_tests = sum(1 for result in self.results.values() if result == "PASSED")
        failed_tests = total_tests - passed_tests
        
        print(f"\n📈 Test Summary:")
        print(f"  Total Tests: {total_tests}")
        print(f"  Passed: {passed_tests}")
        print(f"  Failed: {failed_tests}")
        print(f"  Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        print(f"\n✅ PASSED TESTS ({passed_tests}):")
        for test, result in self.results.items():
            if result == "PASSED":
                print(f"  ✅ {test}")
        
        if failed_tests > 0:
            print(f"\n❌ FAILED TESTS ({failed_tests}):")
            for test, result in self.results.items():
                if result == "FAILED":
                    print(f"  ❌ {test}")
        
        print("\n" + "="*60)
        
        if failed_tests == 0:
            print("🎉 ALL TESTS PASSED! JARVIS A.I. is ready to use!")
        else:
            print(f"⚠️  {failed_tests} test(s) failed. Please check the failed components.")
        
        print("="*60)
    
    def run_all_tests(self):
        """Run all test suites"""
        print("🤖 JARVIS A.I. - COMPREHENSIVE TEST SUITE")
        print("="*60)
        
        self.test_imports()
        self.test_data_files()
        self.test_media_files()
        self.test_voice_recognition_setup()
        self.test_system_integration()
        self.test_core_functions()
        self.test_file_operations()
        self.test_web_functionality()
        self.test_system_commands()
        self.test_focus_mode()
        self.test_game_functionality()
        self.test_keyboard_control()
        self.test_code_scanner()
        
        self.generate_report()

def main():
    """Main test execution"""
    tester = JarvisTester()
    tester.run_all_tests()

if __name__ == "__main__":
    main()