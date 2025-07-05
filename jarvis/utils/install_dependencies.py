#!/usr/bin/env python3
"""
JARVIS A.I. - Dependency Installation Script
Automatically installs all required modules for JARVIS A.I.
"""

import subprocess
import sys
import os
from pathlib import Path

class DependencyInstaller:
    def __init__(self):
        self.install_results = {}
        self.requirements_file = Path(__file__).parent / 'requirements.txt'
        
    def check_python_version(self):
        """Check if Python version is compatible"""
        print("🐍 Checking Python version...")
        version = sys.version_info
        if version.major >= 3 and version.minor >= 8:
            print(f"  ✅ Python {version.major}.{version.minor}.{version.micro} - PASSED")
            return True
        else:
            print(f"  ❌ Python {version.major}.{version.minor}.{version.micro} - FAILED")
            print("  ⚠️  JARVIS A.I. requires Python 3.8 or higher")
            return False
    
    def upgrade_pip(self):
        """Upgrade pip to latest version"""
        print("\n📦 Upgrading pip...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
            print("  ✅ pip upgraded successfully")
            return True
        except subprocess.CalledProcessError:
            print("  ❌ Failed to upgrade pip")
            return False
    
    def install_setuptools(self):
        """Install/upgrade setuptools"""
        print("\n🔧 Installing setuptools...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "setuptools", "wheel"])
            print("  ✅ setuptools installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("  ❌ Failed to install setuptools")
            return False
    
    def install_pipwin(self):
        """Install pipwin for Windows-specific packages"""
        print("\n🔧 Installing pipwin (for Windows compatibility)...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pipwin"])
            print("  ✅ pipwin installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("  ❌ Failed to install pipwin")
            return False
    
    def install_from_requirements(self):
        """Install modules from requirements.txt"""
        print("\n📋 Installing modules from requirements.txt...")
        
        if not self.requirements_file.exists():
            print("  ❌ requirements.txt not found")
            return False
        
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", "-r", str(self.requirements_file)
            ])
            print("  ✅ All modules installed successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"  ❌ Failed to install modules: {e}")
            return False
    
    def install_individual_modules(self):
        """Install modules individually with error handling"""
        print("\n🔧 Installing modules individually...")
        
        # Core modules (essential) - more flexible versions
        core_modules = [
            "pyttsx3>=2.90",
            "SpeechRecognition>=3.10.0",
            "pyautogui>=0.9.54",
            "requests>=2.31.0",
            "beautifulsoup4>=4.12.2",
            "pygame>=2.5.2",
            "plyer>=2.1.0",
            "matplotlib>=3.7.0",
            "numpy>=1.24.0",
            "pywhatkit>=5.4",
            "googletrans>=4.0.0rc1",
            "speedtest-cli>=2.1.3",
            "wikipedia>=1.4.0",
            "Pillow>=10.0.0"
        ]
        
        # Optional modules (may fail on some systems)
        optional_modules = [
            "pynput>=1.7.6",
            "playsound>=1.3.0",
            "gTTS>=2.3.2",
            "lxml>=4.9.3"
        ]
        
        # Install core modules
        print("  📦 Installing core modules...")
        for module in core_modules:
            try:
                subprocess.check_call([
                    sys.executable, "-m", "pip", "install", module
                ])
                self.install_results[module.split('>=')[0]] = "PASSED"
                print(f"    ✅ {module.split('>=')[0]} - PASSED")
            except subprocess.CalledProcessError:
                self.install_results[module.split('>=')[0]] = "FAILED"
                print(f"    ❌ {module.split('>=')[0]} - FAILED")
        
        # Install optional modules
        print("  📦 Installing optional modules...")
        for module in optional_modules:
            try:
                subprocess.check_call([
                    sys.executable, "-m", "pip", "install", module
                ])
                self.install_results[module.split('>=')[0]] = "PASSED"
                print(f"    ✅ {module.split('>=')[0]} - PASSED")
            except subprocess.CalledProcessError:
                self.install_results[module.split('>=')[0]] = "FAILED"
                print(f"    ❌ {module.split('>=')[0]} - FAILED")
        
        return True
    
    def install_problematic_modules(self):
        """Install modules that might need special handling"""
        print("\n🔧 Installing problematic modules with special handling...")
        
        # Try to install PyAudio using pipwin
        try:
            subprocess.check_call([sys.executable, "-m", "pipwin", "install", "pyaudio"])
            self.install_results["PyAudio"] = "PASSED"
            print("    ✅ PyAudio - PASSED (via pipwin)")
        except subprocess.CalledProcessError:
            try:
                subprocess.check_call([sys.executable, "-m", "pip", "install", "PyAudio"])
                self.install_results["PyAudio"] = "PASSED"
                print("    ✅ PyAudio - PASSED (via pip)")
            except subprocess.CalledProcessError:
                self.install_results["PyAudio"] = "FAILED"
                print("    ❌ PyAudio - FAILED (try manual installation)")
        
        # Try to install wolframalpha
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "wolframalpha"])
            self.install_results["wolframalpha"] = "PASSED"
            print("    ✅ wolframalpha - PASSED")
        except subprocess.CalledProcessError:
            self.install_results["wolframalpha"] = "FAILED"
            print("    ❌ wolframalpha - FAILED (optional)")
    
    def test_imports(self):
        """Test if key modules can be imported"""
        print("\n🧪 Testing module imports...")
        
        test_modules = [
            "pyttsx3", "speech_recognition", "pyautogui", "requests",
            "bs4", "pygame", "plyer", "matplotlib", "numpy",
            "pywhatkit", "googletrans", "speedtest", "wikipedia", "PIL"
        ]
        
        for module in test_modules:
            try:
                __import__(module)
                print(f"  ✅ {module} - PASSED")
            except ImportError:
                print(f"  ❌ {module} - FAILED")
    
    def generate_report(self):
        """Generate installation report"""
        print("\n" + "="*60)
        print("📊 JARVIS A.I. - DEPENDENCY INSTALLATION REPORT")
        print("="*60)
        
        total_modules = len(self.install_results)
        passed_modules = sum(1 for result in self.install_results.values() if result == "PASSED")
        failed_modules = total_modules - passed_modules
        
        print(f"\n📈 Installation Summary:")
        print(f"  Total Modules: {total_modules}")
        print(f"  Successfully Installed: {passed_modules}")
        print(f"  Failed Installations: {failed_modules}")
        print(f"  Success Rate: {(passed_modules/total_modules)*100:.1f}%")
        
        if failed_modules > 0:
            print(f"\n❌ Failed Installations:")
            for module, result in self.install_results.items():
                if result == "FAILED":
                    print(f"  ❌ {module}")
        
        print("\n" + "="*60)
        
        if failed_modules == 0:
            print("🎉 ALL MODULES INSTALLED SUCCESSFULLY!")
            print("JARVIS A.I. is ready to use!")
        else:
            print(f"⚠️  {failed_modules} module(s) failed to install.")
            print("Some features may not work properly.")
            print("\n💡 Troubleshooting tips:")
            print("  - Try running: pip install --upgrade setuptools wheel")
            print("  - For PyAudio: pip install pipwin && pipwin install pyaudio")
            print("  - For wolframalpha: pip install wolframalpha (optional)")
        
        print("="*60)
    
    def run_installation(self):
        """Run complete installation process"""
        print("🤖 JARVIS A.I. - DEPENDENCY INSTALLATION")
        print("="*60)
        
        # Check Python version
        if not self.check_python_version():
            print("❌ Python version incompatible. Please upgrade to Python 3.8+")
            return
        
        # Upgrade pip
        self.upgrade_pip()
        
        # Install setuptools
        self.install_setuptools()
        
        # Install pipwin (for Windows)
        self.install_pipwin()
        
        # Try installing from requirements file first
        if not self.install_from_requirements():
            print("  ⚠️  Requirements file installation failed, trying individual modules...")
            self.install_individual_modules()
        
        # Install problematic modules separately
        self.install_problematic_modules()
        
        # Test imports
        self.test_imports()
        
        # Generate report
        self.generate_report()

def main():
    """Main installation function"""
    installer = DependencyInstaller()
    installer.run_installation()

if __name__ == "__main__":
    main() 