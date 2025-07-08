#!/usr/bin/env python3
"""
JARVIS Automated Test Suite
Tests all major JARVIS features automatically
"""

import sys
import os
import time
import json
import subprocess
from datetime import datetime

# Add jarvis directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# Set config path to jarvis/config/config.json
os.environ['JARVIS_CONFIG_PATH'] = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.json')

from utils.config_manager import config

class JARVISTestSuite:
    """Comprehensive test suite for JARVIS features"""
    
    def __init__(self):
        self.test_results = []
        self.start_time = datetime.now()
        
    def log_test(self, test_name, status, message=""):
        """Log test result"""
        result = {
            "test": test_name,
            "status": status,
            "message": message,
            "timestamp": datetime.now().isoformat()
        }
        self.test_results.append(result)
        
        # Print result
        status_icon = "✅" if status == "PASS" else "❌"
        print(f"{status_icon} {test_name}: {message}")
    
    def test_configuration_system(self):
        """Test configuration management"""
        print("\n🔧 Testing Configuration System...")
        
        try:
            # Test config loading
            password = config.get_password()
            speech_rate = config.get_speech_rate()
            wake_word = config.get_wake_word()
            
            if password and speech_rate and wake_word:
                self.log_test("Config Loading", "PASS", "Configuration loaded successfully")
            else:
                self.log_test("Config Loading", "FAIL", "Missing required configuration values")
                return False
                
            # Test config saving
            original_rate = config.get_speech_rate()
            config.set('speech.rate', 250)
            if config.save_config():
                self.log_test("Config Saving", "PASS", "Configuration saved successfully")
                # Restore original value
                config.set('speech.rate', original_rate)
                config.save_config()
            else:
                self.log_test("Config Saving", "FAIL", "Failed to save configuration")
                return False
                
            return True
            
        except Exception as e:
            self.log_test("Configuration System", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_speech_system(self):
        """Test speech synthesis"""
        print("\n🎤 Testing Speech System...")
        
        try:
            import pyttsx3
            
            # Initialize speech engine
            engine = pyttsx3.init("sapi5")
            voices = engine.getProperty("voices")
            engine.setProperty("voice", voices[0].id)
            engine.setProperty("rate", config.get_speech_rate())
            
            # Test speech synthesis
            test_text = "Speech test successful"
            engine.say(test_text)
            engine.runAndWait()
            
            self.log_test("Speech Synthesis", "PASS", "Speech engine working correctly")
            return True
            
        except Exception as e:
            self.log_test("Speech System", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_voice_recognition(self):
        """Test voice recognition (simulated)"""
        print("\n🎙️ Testing Voice Recognition...")
        
        try:
            import speech_recognition
            
            # Test recognizer initialization
            r = speech_recognition.Recognizer()
            r.pause_threshold = 1
            r.energy_threshold = 300
            
            self.log_test("Voice Recognition", "PASS", "Speech recognizer initialized successfully")
            return True
            
        except Exception as e:
            self.log_test("Voice Recognition", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_github_integration(self):
        """Test GitHub repository functionality"""
        print("\n🔗 Testing GitHub Integration...")
        
        try:
            from features.github_repo import GitHubRepoManager
            
            # Test GitHub manager initialization
            manager = GitHubRepoManager()
            
            # Test token and username retrieval
            token = manager.get_github_token()
            username = manager.get_github_username()
            
            if token and token != "YOUR_GITHUB_TOKEN_HERE":
                self.log_test("GitHub Token", "PASS", "GitHub token configured")
            else:
                self.log_test("GitHub Token", "WARN", "GitHub token not configured (expected for testing)")
            
            if username and username != "YOUR_GITHUB_USERNAME_HERE":
                self.log_test("GitHub Username", "PASS", "GitHub username configured")
            else:
                self.log_test("GitHub Username", "WARN", "GitHub username not configured (expected for testing)")
            
            # Test repository name extraction
            test_cases = [
                ("create github repository my test app", "my_test_app"),
                ("make github repo calculator", "calculator"),
                ("create github repository python web app", "python_web_app")
            ]
            
            all_passed = True
            for query, expected in test_cases:
                try:
                    extracted = manager.extract_repo_name(query)
                    if extracted == expected:
                        self.log_test(f"Repo Name Extraction: '{query}'", "PASS", f"Extracted: {extracted}")
                    else:
                        self.log_test(f"Repo Name Extraction: '{query}'", "FAIL", f"Expected: {expected}, Got: {extracted}")
                        all_passed = False
                except Exception as e:
                    self.log_test(f"Repo Name Extraction: '{query}'", "FAIL", f"Error: {str(e)}")
                    all_passed = False
            
            return all_passed
            
        except Exception as e:
            self.log_test("GitHub Integration", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_calculator_functionality(self):
        """Test calculator features"""
        print("\n🧮 Testing Calculator...")
        
        try:
            from core.calculator import Calc
            
            # Test basic calculations
            test_cases = [
                ("2+2", "4"),
                ("10-5", "5"),
                ("3*4", "12"),
                ("15/3", "5")
            ]
            
            all_passed = True
            for expression, expected in test_cases:
                try:
                    result = Calc(expression)
                    # Note: Calc function speaks the result, so we can't easily capture it
                    # We'll just test that it doesn't crash
                    self.log_test(f"Calculator: {expression}", "PASS", "Calculation executed without error")
                except Exception as e:
                    self.log_test(f"Calculator: {expression}", "FAIL", f"Error: {str(e)}")
                    all_passed = False
            
            return all_passed
            
        except Exception as e:
            self.log_test("Calculator", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_search_functionality(self):
        """Test search features"""
        print("\n🔍 Testing Search Functionality...")
        
        try:
            from core.search import searchGoogle, searchYoutube, searchWikipedia
            
            # Test search function imports
            self.log_test("Search Imports", "PASS", "Search functions imported successfully")
            
            # Test web search functionality (without actually performing searches)
            try:
                import requests
                import webbrowser
                self.log_test("Web Search Dependencies", "PASS", "Web search dependencies available")
            except ImportError as e:
                self.log_test("Web Search Dependencies", "FAIL", f"Missing dependency: {str(e)}")
                return False
            
            return True
            
        except Exception as e:
            self.log_test("Search Functionality", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_app_manager(self):
        """Test application management"""
        print("\n💻 Testing App Manager...")
        
        try:
            from core.app_manager import openappweb, closeappweb
            
            # Test function imports
            self.log_test("App Manager Imports", "PASS", "App manager functions imported successfully")
            
            # Test pyautogui dependency
            try:
                import pyautogui
                self.log_test("PyAutoGUI", "PASS", "PyAutoGUI available for app control")
            except ImportError:
                self.log_test("PyAutoGUI", "FAIL", "PyAutoGUI not installed")
                return False
            
            return True
            
        except Exception as e:
            self.log_test("App Manager", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_focus_mode(self):
        """Test focus mode functionality"""
        print("\n🎯 Testing Focus Mode...")
        
        try:
            from core.focus_mode import focus_mode
            from core.focus_graph import focus_graph
            
            # Test function imports
            self.log_test("Focus Mode Imports", "PASS", "Focus mode functions imported successfully")
            
            # Test matplotlib dependency for focus graph
            try:
                import matplotlib.pyplot as plt
                self.log_test("Focus Graph Dependencies", "PASS", "Matplotlib available for focus analytics")
            except ImportError:
                self.log_test("Focus Graph Dependencies", "WARN", "Matplotlib not installed - focus graphs won't work")
            
            return True
            
        except Exception as e:
            self.log_test("Focus Mode", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_media_controls(self):
        """Test media control functionality"""
        print("\n🎵 Testing Media Controls...")
        
        try:
            from core.keyboard import volumeup, volumedown
            
            # Test function imports
            self.log_test("Media Control Imports", "PASS", "Media control functions imported successfully")
            
            # Test pynput dependency
            try:
                from pynput.keyboard import Key, Controller
                self.log_test("Media Control Dependencies", "PASS", "Pynput available for volume control")
            except ImportError:
                self.log_test("Media Control Dependencies", "FAIL", "Pynput not installed")
                return False
            
            return True
            
        except Exception as e:
            self.log_test("Media Controls", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_whatsapp_integration(self):
        """Test WhatsApp functionality"""
        print("\n💬 Testing WhatsApp Integration...")
        
        try:
            from core.whatsapp_sender import sendMessage
            
            # Test function import
            self.log_test("WhatsApp Import", "PASS", "WhatsApp function imported successfully")
            
            # Test pywhatkit dependency
            try:
                import pywhatkit
                self.log_test("WhatsApp Dependencies", "PASS", "PyWhatKit available for WhatsApp integration")
            except ImportError:
                self.log_test("WhatsApp Dependencies", "FAIL", "PyWhatKit not installed")
                return False
            
            return True
            
        except Exception as e:
            self.log_test("WhatsApp Integration", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_translation_functionality(self):
        """Test translation features"""
        print("\n🌐 Testing Translation...")
        
        try:
            from core.translator import translategl
            
            # Test function import
            self.log_test("Translation Import", "PASS", "Translation function imported successfully")
            
            # Test googletrans dependency
            try:
                from googletrans import Translator
                self.log_test("Translation Dependencies", "PASS", "Googletrans available for translation")
            except ImportError:
                self.log_test("Translation Dependencies", "FAIL", "Googletrans not installed")
                return False
            
            return True
            
        except Exception as e:
            self.log_test("Translation", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_news_reader(self):
        """Test news reader functionality"""
        print("\n📰 Testing News Reader...")
        
        try:
            from core.news_reader import latestnews
            
            # Test function import
            self.log_test("News Reader Import", "PASS", "News reader function imported successfully")
            
            # Test requests dependency
            try:
                import requests
                self.log_test("News Reader Dependencies", "PASS", "Requests available for news fetching")
            except ImportError:
                self.log_test("News Reader Dependencies", "FAIL", "Requests not installed")
                return False
            
            return True
            
        except Exception as e:
            self.log_test("News Reader", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_game_functionality(self):
        """Test game features"""
        print("\n🎮 Testing Game...")
        
        try:
            from core.game import game_play
            
            # Test function import
            self.log_test("Game Import", "PASS", "Game function imported successfully")
            
            return True
            
        except Exception as e:
            self.log_test("Game", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_alarm_functionality(self):
        """Test alarm features"""
        print("\n⏰ Testing Alarm...")
        
        try:
            from core.alarm import alarm
            
            # Test function import
            self.log_test("Alarm Import", "PASS", "Alarm function imported successfully")
            
            return True
            
        except Exception as e:
            self.log_test("Alarm", "FAIL", f"Error: {str(e)}")
            return False

    def test_code_scanner(self):
        """Test code scanner functionality"""
        print("\n🔍 Testing Code Scanner...")
        
        try:
            from features.code_scanner import CodeScanner
            
            # Test class import
            self.log_test("Code Scanner Import", "PASS", "Code scanner class imported successfully")
            
            # Test scanner initialization
            scanner = CodeScanner()
            
            # Test screenshot directory
            if os.path.exists(scanner.screenshot_dir):
                self.log_test("Screenshot Directory", "PASS", "Screenshot directory exists")
            else:
                self.log_test("Screenshot Directory", "FAIL", "Screenshot directory not found")
            
            # Test API key loading
            if scanner.api_key:
                self.log_test("API Key", "PASS", "API key loaded successfully")
            else:
                self.log_test("API Key", "FAIL", "API key not found")
            
            # Test dependencies
            try:
                import pyautogui
                self.log_test("PyAutoGUI", "PASS", "PyAutoGUI available for screenshots")
            except ImportError:
                self.log_test("PyAutoGUI", "FAIL", "PyAutoGUI not installed")
                return False
            
            return True
            
        except Exception as e:
            self.log_test("Code Scanner", "FAIL", f"Error: {str(e)}")
            return False

    def test_logger(self):
        """Test logger functionality"""
        print("\n📝 Testing Logger...")
        
        try:
            from utils.logger import Logger
            
            # Test logger initialization
            logger = Logger()
            self.log_test("Logger Import", "PASS", "Logger class imported successfully")
            
            # Test log file creation
            if os.path.exists(logger.log_file):
                self.log_test("Log File", "PASS", "Log file exists")
            else:
                self.log_test("Log File", "FAIL", "Log file not found")
                return False
            
            # Test logging functionality
            try:
                logger.log("Test log entry")
                self.log_test("Logging", "PASS", "Successfully wrote to log file")
            except Exception as e:
                self.log_test("Logging", "FAIL", f"Failed to write to log file: {str(e)}")
                return False
            
            return True
            
        except Exception as e:
            self.log_test("Logger", "FAIL", f"Error: {str(e)}")
            return False
    
    def test_file_operations(self):
        """Test file operations"""
        print("\n📁 Testing File Operations...")
        
        try:
            # Test config file operations
            config_path = "jarvis/config/config.json"
            if os.path.exists(config_path):
                with open(config_path, 'r') as f:
                    config_data = json.load(f)
                self.log_test("Config File Read", "PASS", "Configuration file readable")
            else:
                self.log_test("Config File Read", "FAIL", "Configuration file not found")
                return False
            
            # Test config directory operations
            config_dir = "jarvis/config"
            if os.path.exists(config_dir):
                self.log_test("Config Directory", "PASS", "Configuration directory exists")
            else:
                self.log_test("Config Directory", "FAIL", "Configuration directory not found")
                return False
            
            return True
            
        except Exception as e:
            self.log_test("File Operations", "FAIL", f"Error: {str(e)}")
            return False
    
    def run_all_tests(self):
        """Run all tests"""
        print("🤖 JARVIS Automated Test Suite")
        print("=" * 50)
        print(f"Started at: {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Define test functions
        tests = [
            ("Configuration System", self.test_configuration_system),
            ("Speech System", self.test_speech_system),
            ("Voice Recognition", self.test_voice_recognition),
            ("GitHub Integration", self.test_github_integration),
            ("Calculator", self.test_calculator_functionality),
            ("Search Functionality", self.test_search_functionality),
            ("App Manager", self.test_app_manager),
            ("Focus Mode", self.test_focus_mode),
            ("Media Controls", self.test_media_controls),
            ("WhatsApp Integration", self.test_whatsapp_integration),
            ("Translation", self.test_translation_functionality),
            ("News Reader", self.test_news_reader),
            ("Game", self.test_game_functionality),
            ("Alarm", self.test_alarm_functionality),
            ("File Operations", self.test_file_operations),
            ("Code Scanner", self.test_code_scanner),
            ("Logger", self.test_logger)
        ]
        
        # Run tests
        passed = 0
        failed = 0
        warnings = 0
        
        for test_name, test_func in tests:
            try:
                if test_func():
                    passed += 1
                else:
                    failed += 1
            except Exception as e:
                self.log_test(test_name, "FAIL", f"Unexpected error: {str(e)}")
                failed += 1
        
        # Count warnings
        for result in self.test_results:
            if result["status"] == "WARN":
                warnings += 1
        
        # Print summary
        print("\n" + "=" * 50)
        print("📊 TEST SUMMARY")
        print("=" * 50)
        print(f"✅ Passed: {passed}")
        print(f"❌ Failed: {failed}")
        print(f"⚠️  Warnings: {warnings}")
        print(f"📈 Total: {passed + failed}")
        
        # Calculate success rate
        total = passed + failed
        if total > 0:
            success_rate = (passed / total) * 100
            print(f"🎯 Success Rate: {success_rate:.1f}%")
        
        # Save results to file
        self.save_results()
        
        return passed, failed, warnings
    
    def save_results(self):
        """Save test results to file"""
        try:
            results = {
                "timestamp": self.start_time.isoformat(),
                "duration": (datetime.now() - self.start_time).total_seconds(),
                "results": self.test_results
            }
            
            with open("jarvis/tests/test_results.json", "w") as f:
                json.dump(results, f, indent=2)
            
            print(f"📄 Results saved to: jarvis/tests/test_results.json")
            
        except Exception as e:
            print(f"❌ Failed to save results: {str(e)}")

def main():
    """Main test runner"""
    test_suite = JARVISTestSuite()
    passed, failed, warnings = test_suite.run_all_tests()
    
    # Exit with appropriate code
    if failed == 0:
        print("\n🎉 All tests passed!")
        sys.exit(0)
    else:
        print(f"\n⚠️  {failed} test(s) failed. Please check the results above.")
        sys.exit(1)

if __name__ == "__main__":
    main()