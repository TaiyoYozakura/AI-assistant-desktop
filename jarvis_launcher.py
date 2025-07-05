#!/usr/bin/env python3
"""
JARVIS AI Assistant Launcher
Double-click this file to start JARVIS
"""

import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox

def check_python():
    """Check if Python is available"""
    try:
        result = subprocess.run(['python', '--version'], 
                              capture_output=True, text=True)
        return True, result.stdout.strip()
    except:
        return False, "Python not found"

def check_jarvis_files():
    """Check if JARVIS files exist"""
    required_files = ['main.py', 'jarvis/core/main.py']
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    return len(missing_files) == 0, missing_files

def start_jarvis():
    """Start JARVIS"""
    try:
        # Change to the script's directory
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        
        # Check Python
        python_ok, python_version = check_python()
        if not python_ok:
            messagebox.showerror("Error", f"Python not found!\n{python_version}")
            return
        
        # Check JARVIS files
        files_ok, missing_files = check_jarvis_files()
        if not files_ok:
            messagebox.showerror("Error", f"JARVIS files missing:\n{', '.join(missing_files)}")
            return
        
        # Start JARVIS
        print("🚀 Starting JARVIS...")
        subprocess.run(['python', 'main.py'])
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to start JARVIS:\n{str(e)}")

def create_gui():
    """Create a simple GUI launcher"""
    root = tk.Tk()
    root.title("JARVIS AI Assistant")
    root.geometry("400x300")
    root.configure(bg='#2b2b2b')
    
    # Center the window
    root.eval('tk::PlaceWindow . center')
    
    # Title
    title_label = tk.Label(root, text="JARVIS AI ASSISTANT", 
                          font=("Arial", 20, "bold"), 
                          bg='#2b2b2b', fg='#00ff00')
    title_label.pack(pady=20)
    
    # Subtitle
    subtitle_label = tk.Label(root, text="Your Personal AI Assistant", 
                             font=("Arial", 12), 
                             bg='#2b2b2b', fg='#cccccc')
    subtitle_label.pack(pady=10)
    
    # Start button
    start_button = tk.Button(root, text="🚀 START JARVIS", 
                            command=start_jarvis,
                            font=("Arial", 14, "bold"),
                            bg='#00ff00', fg='#000000',
                            width=20, height=2)
    start_button.pack(pady=30)
    
    # Status
    status_label = tk.Label(root, text="Click START to launch JARVIS", 
                           font=("Arial", 10), 
                           bg='#2b2b2b', fg='#888888')
    status_label.pack(pady=10)
    
    # Exit button
    exit_button = tk.Button(root, text="❌ Exit", 
                           command=root.quit,
                           font=("Arial", 10),
                           bg='#ff4444', fg='#ffffff')
    exit_button.pack(pady=10)
    
    return root

if __name__ == "__main__":
    # Check if GUI is available
    try:
        root = create_gui()
        root.mainloop()
    except:
        # Fallback to console mode
        print("========================================")
        print("         JARVIS AI ASSISTANT")
        print("========================================")
        print("")
        start_jarvis() 