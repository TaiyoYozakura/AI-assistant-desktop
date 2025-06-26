#!/usr/bin/env python3
"""
Iron Man Jarvis AI Assistant - Main Application
A bilingual (Hindi/English) AI assistant with cinematic GUI and voice recognition
"""

import tkinter as tk
from tkinter import ttk
import threading
import sys
import os

# Add current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from jarvis_ai import JarvisAI
from gui_components import JarvisGUI

class JarvisApplication:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("J.A.R.V.I.S - Just A Rather Very Intelligent System")
        self.root.geometry("1200x800")
        self.root.configure(bg='#000000')
        self.root.resizable(True, True)
        
        # Initialize Jarvis AI
        self.jarvis = JarvisAI()
        
        # Initialize GUI
        self.gui = JarvisGUI(self.root, self.jarvis)
        
        # Setup window properties
        self.setup_window()
        
        # Start Jarvis AI in background thread
        self.start_jarvis_thread()
    
    def setup_window(self):
        """Setup window properties and styling"""
        try:
            # Set window icon if available
            icon_path = os.path.join(os.path.dirname(__file__), "assets", "jarvis_icon.svg")
            if os.path.exists(icon_path):
                # Note: tkinter doesn't support SVG directly, but we'll handle it gracefully
                pass
        except Exception as e:
            print(f"Could not set window icon: {e}")
        
        # Center window on screen
        self.center_window()
        
        # Handle window close event
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
    
    def start_jarvis_thread(self):
        """Start Jarvis AI in a separate thread"""
        self.jarvis_thread = threading.Thread(target=self.jarvis.start, daemon=True)
        self.jarvis_thread.start()
    
    def on_closing(self):
        """Handle application closing"""
        print("Shutting down Jarvis...")
        self.jarvis.shutdown()
        self.root.quit()
        self.root.destroy()
    
    def run(self):
        """Start the application"""
        print("Starting Jarvis AI Assistant...")
        print("Initializing systems...")
        
        # Start GUI main loop
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            print("\nShutdown requested...")
            self.on_closing()

def main():
    """Main entry point"""
    try:
        app = JarvisApplication()
        app.run()
    except Exception as e:
        print(f"Fatal error starting Jarvis: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
