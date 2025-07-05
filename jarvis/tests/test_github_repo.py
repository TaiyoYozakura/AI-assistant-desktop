#!/usr/bin/env python3
"""
Test script for GitHub Repository Feature
"""

import os
import sys

# Add the parent directory to the path to import the feature
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_github_repo_import():
    """Test if the GitHub repository module can be imported"""
    try:
        from features.github_repo import GitHubRepoManager, create_github_repository
        print("✅ GitHub repository module imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Failed to import GitHub repository module: {e}")
        return False

def test_github_repo_manager():
    """Test GitHub repository manager initialization"""
    try:
        from features.github_repo import GitHubRepoManager
        manager = GitHubRepoManager()
        print("✅ GitHub repository manager initialized successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to initialize GitHub repository manager: {e}")
        return False

def test_repo_name_extraction():
    """Test repository name extraction from voice commands"""
    try:
        from features.github_repo import GitHubRepoManager
        manager = GitHubRepoManager()
        
        test_queries = [
            "create github repository my project",
            "make github repo test app",
            "create repository hello world",
            "github repo calculator app"
        ]
        
        expected_names = [
            "my_project",
            "test_app", 
            "hello_world",
            "calculator_app"
        ]
        
        for i, query in enumerate(test_queries):
            extracted_name = manager.extract_repo_name(query)
            expected_name = expected_names[i]
            
            if extracted_name == expected_name:
                print(f"✅ Repository name extraction correct: '{query}' → '{extracted_name}'")
            else:
                print(f"❌ Repository name extraction failed: '{query}' → '{extracted_name}' (expected: '{expected_name}')")
                return False
        
        return True
    except Exception as e:
        print(f"❌ Repository name extraction test failed: {e}")
        return False

def test_dependencies():
    """Test if required dependencies are available"""
    required_modules = [
        'requests',
        'pyttsx3', 
        'speech_recognition',
        'subprocess',
        'json',
        'pathlib'
    ]
    
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module} module available")
        except ImportError:
            print(f"❌ {module} module missing")
            missing_modules.append(module)
    
    if missing_modules:
        print(f"❌ Missing modules: {missing_modules}")
        return False
    else:
        print("✅ All required dependencies are available")
        return True

def main():
    """Run all tests"""
    print("🧪 Testing GitHub Repository Feature")
    print("=" * 50)
    
    tests = [
        ("Dependencies", test_dependencies),
        ("Module Import", test_github_repo_import),
        ("Manager Initialization", test_github_repo_manager),
        ("Repository Name Extraction", test_repo_name_extraction)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Testing: {test_name}")
        print("-" * 30)
        
        if test_func():
            passed += 1
            print(f"✅ {test_name} PASSED")
        else:
            print(f"❌ {test_name} FAILED")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! GitHub repository feature is ready to use.")
    else:
        print("⚠️  Some tests failed. Please check the installation and dependencies.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 