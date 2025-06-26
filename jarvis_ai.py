"""
Jarvis AI Core - Main AI Assistant Logic
Handles voice recognition, processing, and AI responses
"""

import threading
import time
import queue
import os
from datetime import datetime

from voice_processor import VoiceProcessor
from openai_handler import OpenAIHandler
from system_automation import SystemAutomation
from config import Config

class JarvisAI:
    def __init__(self):
        self.config = Config()
        self.is_running = False
        self.is_listening = False
        self.wake_word_detected = False
        
        # Initialize components
        self.voice_processor = VoiceProcessor()
        self.openai_handler = OpenAIHandler()
        self.system_automation = SystemAutomation()
        
        # Communication queues
        self.command_queue = queue.Queue()
        self.response_queue = queue.Queue()
        self.status_queue = queue.Queue()
        
        # Callbacks for GUI updates
        self.status_callback = None
        self.response_callback = None
        self.listening_callback = None
        
        print("Jarvis AI initialized successfully")
    
    def set_callbacks(self, status_callback=None, response_callback=None, listening_callback=None):
        """Set callback functions for GUI updates"""
        self.status_callback = status_callback
        self.response_callback = response_callback
        self.listening_callback = listening_callback
    
    def update_status(self, message):
        """Update status message"""
        if self.status_callback:
            self.status_callback(message)
        print(f"Status: {message}")
    
    def send_response(self, message, language='en'):
        """Send response to user"""
        if self.response_callback:
            self.response_callback(message, language)
        
        # Speak the response
        self.voice_processor.speak(message, language)
    
    def update_listening_status(self, is_listening):
        """Update listening status"""
        self.is_listening = is_listening
        if self.listening_callback:
            self.listening_callback(is_listening)
    
    def start(self):
        """Start Jarvis AI main loop"""
        self.is_running = True
        self.update_status("Jarvis is online and ready")
        
        # Check audio availability and update GUI
        if self.voice_processor.audio_available:
            self.update_status("Audio system ready - Voice commands available")
        else:
            self.update_status("Text-only mode - Voice commands unavailable")
        
        # Initial greeting
        greeting = self.get_greeting()
        self.send_response(greeting['message'], greeting['language'])
        
        # Start listening loop
        self.listening_loop()
    
    def listening_loop(self):
        """Main listening loop"""
        # Check if audio is available
        if not self.voice_processor.audio_available:
            self.update_status("Audio not available - Use manual input for commands")
            self.update_listening_status(False)
            # Keep the loop running but don't try to listen
            while self.is_running:
                time.sleep(1)
            return
            
        while self.is_running:
            try:
                self.update_status("Listening for wake word...")
                self.update_listening_status(True)
                
                # Listen for wake word or command
                audio_data = self.voice_processor.listen_for_wake_word()
                
                if audio_data:
                    # Process the audio
                    command_text, language = self.voice_processor.process_audio(audio_data)
                    
                    if command_text:
                        self.update_status(f"Processing command: {command_text}")
                        self.process_command(command_text, language)
                
                # Small delay to prevent excessive CPU usage
                time.sleep(0.1)
                
            except Exception as e:
                print(f"Error in listening loop: {e}")
                self.update_status(f"Error: {str(e)}")
                time.sleep(1)
    
    def process_command(self, command_text, language):
        """Process a voice command"""
        try:
            self.update_listening_status(False)
            self.update_status("Processing command...")
            
            # Check if it's a system command
            system_response = self.system_automation.handle_command(command_text, language)
            
            if system_response:
                self.send_response(system_response['message'], system_response['language'])
                return
            
            # If not a system command, send to OpenAI
            ai_response = self.openai_handler.get_response(command_text, language)
            
            if ai_response:
                self.send_response(ai_response['message'], ai_response['language'])
            else:
                error_msg = "I'm sorry, I couldn't process that request." if language == 'en' else "माफ़ करें, मैं उस अनुरोध को संसाधित नहीं कर सका।"
                self.send_response(error_msg, language)
        
        except Exception as e:
            print(f"Error processing command: {e}")
            error_msg = f"An error occurred: {str(e)}"
            self.send_response(error_msg, language)
        
        finally:
            self.update_listening_status(True)
    
    def get_greeting(self):
        """Get appropriate greeting based on time"""
        current_hour = datetime.now().hour
        
        if current_hour < 12:
            return {
                'message': "Good morning, sir. Jarvis is online and ready to assist you.",
                'language': 'en'
            }
        elif current_hour < 17:
            return {
                'message': "Good afternoon, sir. How may I help you today?",
                'language': 'en'
            }
        else:
            return {
                'message': "Good evening, sir. Jarvis at your service.",
                'language': 'en'
            }
    
    def manual_command(self, command_text, language='en'):
        """Process a manual command from GUI"""
        threading.Thread(
            target=self.process_command,
            args=(command_text, language),
            daemon=True
        ).start()
    
    def toggle_listening(self):
        """Toggle listening state"""
        self.is_listening = not self.is_listening
        self.update_listening_status(self.is_listening)
        
        if self.is_listening:
            self.update_status("Listening resumed")
        else:
            self.update_status("Listening paused")
    
    def shutdown(self):
        """Shutdown Jarvis AI"""
        self.is_running = False
        self.update_status("Jarvis is shutting down...")
        
        # Cleanup components
        self.voice_processor.cleanup()
        
        print("Jarvis AI shutdown complete")
