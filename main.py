#!/usr/bin/env python3
"""
JARVIS AI Assistant - Main Entry Point
This is the main entry point for running JARVIS after reorganization.
"""

import sys
import os

# Add jarvis directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'jarvis'))

def main():
    """Main entry point for JARVIS"""
    try:
        # Import and run JARVIS main function
        from jarvis.core.main import main as jarvis_main
        
        print("🤖 Starting JARVIS AI Assistant...")
        print("📁 Using reorganized file structure")
        
        # Run JARVIS
        jarvis_main()
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Make sure you're running this from the project root directory")
        print("📁 Expected structure: JARVIS-A.I/main.py")
        
    except Exception as e:
        print(f"❌ Error starting JARVIS: {e}")
        print("🔧 Please check the installation and try again")

if __name__ == "__main__":
    main() 