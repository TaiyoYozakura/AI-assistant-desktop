#!/usr/bin/env python3
"""
Simple JARVIS Test Runner
Quick test for core JARVIS functionality
"""

import sys
import os

# Add jarvis directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'jarvis'))

def test_imports():
    """Test if all core modules can be imported"""
    print("🔧 Testing JARVIS imports...")
    
    modules_to_test = [
        ("Configuration", "utils.config_manager"),
        ("Main Core", "core.main"),
        ("GitHub Integration", "features.github_repo"),
        ("Speech", "core.greeting"),
        ("Calculator", "core.calculator"),
        ("Search", "core.search"),
        ("App Manager", "core.app_manager"),
        ("Focus Mode", "core.focus_mode"),
        ("Media Controls", "core.keyboard"),
        ("WhatsApp", "core.whatsapp_sender"),
        ("Translation", "core.translator"),
        ("News Reader", "core.news_reader"),
        ("Game", "core.game"),
        ("Alarm", "core.alarm")
    ]
    
    passed = 0
    failed = 0
    
    for module_name, module_path in modules_to_test:
        try:
            __import__(module_path)
            print(f"✅ {module_name}: Import successful")
            passed += 1
        except ImportError as e:
            print(f"❌ {module_name}: Import failed - {str(e)}")
            failed += 1
        except Exception as e:
            print(f"❌ {module_name}: Error - {str(e)}")
            failed += 1
    
    print(f"\n📊 Results: {passed} passed, {failed} failed")
    return failed == 0

def test_configuration():
    """Test configuration system"""
    print("\n⚙️ Testing configuration system...")
    
    try:
        from jarvis.utils.config_manager import config
        
        # Test basic config access
        password = config.get_password()
        speech_rate = config.get_speech_rate()
        wake_word = config.get_wake_word()
        
        if password and speech_rate and wake_word:
            print("✅ Configuration: All settings accessible")
            return True
        else:
            print("❌ Configuration: Missing required settings")
            return False
            
    except Exception as e:
        print(f"❌ Configuration: Error - {str(e)}")
        return False

def test_dependencies():
    """Test if required dependencies are installed"""
    print("\n📦 Testing dependencies...")
    
    dependencies = [
        ("pyttsx3", "Speech synthesis"),
        ("speech_recognition", "Voice recognition"),
        ("pyautogui", "System control"),
        ("requests", "Web requests"),
        ("beautifulsoup4", "Web scraping"),
        ("pywhatkit", "WhatsApp integration"),
        ("googletrans", "Translation"),
        ("matplotlib", "Focus analytics"),
        ("pynput", "Media controls")
    ]
    
    passed = 0
    failed = 0
    
    for dep_name, description in dependencies:
        try:
            __import__(dep_name)
            print(f"✅ {dep_name}: {description}")
            passed += 1
        except ImportError:
            print(f"❌ {dep_name}: {description} - Not installed")
            failed += 1
    
    print(f"\n📊 Dependencies: {passed} available, {failed} missing")
    return failed == 0

def test_file_structure():
    """Test if required files exist"""
    print("\n📁 Testing file structure...")
    
    required_files = [
        "jarvis/core/main.py",
        "jarvis/utils/config_manager.py",
        "jarvis/features/github_repo.py",
        "jarvis/config/config.json",
        "jarvis/tests/test_startup.py"
    ]
    
    passed = 0
    failed = 0
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
            passed += 1
        else:
            print(f"❌ {file_path} - Not found")
            failed += 1
    
    print(f"\n📊 Files: {passed} found, {failed} missing")
    return failed == 0

def main():
    """Run all tests"""
    print("🤖 JARVIS Quick Test Suite")
    print("=" * 40)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Dependencies", test_dependencies),
        ("Configuration", test_configuration),
        ("Module Imports", test_imports)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n🔍 Running: {test_name}")
        result = test_func()
        results.append((test_name, result))
    
    # Print summary
    print("\n" + "=" * 40)
    print("📊 TEST SUMMARY")
    print("=" * 40)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
    
    print(f"\n🎯 Overall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! JARVIS is ready to use.")
        print("\n🚀 To start JARVIS, run: python main.py")
        return True
    else:
        print("⚠️  Some tests failed. Please check the installation.")
        print("\n🔧 To fix issues, run: python jarvis/utils/install_dependencies.py")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 