# Code Scanner Module for JARVIS A.I.
# This module provides functionality to scan code on screen and send to AI for analysis

import os
import time
import pyautogui
import webbrowser
from datetime import datetime
from dotenv import load_dotenv

class CodeScanner:
    def __init__(self, config_path=None):
        """Initialize the code scanner system"""
        # Load environment variables from .env.local file
        load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), '.env.local'))
        
        # Default configuration
        self.config = {
            "api_key": os.getenv("LLM_API_KEY", ""),  # API key from .env.local file
            "screenshot_dir": os.path.join(os.path.dirname(os.path.dirname(__file__)), "media", "screenshots"),
            "default_ai": "gemini",  # Default AI service to use
            "supported_ais": ["gemini", "chatgpt", "gpt", "claude", "bard"],  # List of supported AI services
            "wait_time": 2  # Seconds to wait for browser page load
        }
        
        # Create screenshots directory if it doesn't exist
        os.makedirs(self.config["screenshot_dir"], exist_ok=True)
        
        # Load custom configuration if provided
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    import json
                    custom_config = json.load(f)
                    self.config.update(custom_config.get("code_scanner", {}))
            except Exception as e:
                print(f"Error loading code scanner config: {e}")
        
        # Set instance attributes for commonly accessed config values
        self.screenshot_dir = self.config["screenshot_dir"]
        self.api_key = self.config["api_key"]
        self.default_ai = self.config["default_ai"]
    
    def take_screenshot(self):
        """Take a screenshot of the current screen"""
        try:
            # Generate a filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"code_scan_{timestamp}.png"
            filepath = os.path.join(self.config["screenshot_dir"], filename)
            
            # Take the screenshot
            screenshot = pyautogui.screenshot()
            screenshot.save(filepath)
            
            print(f"Screenshot saved to {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Error taking screenshot: {e}")
            return None
    
    def scan_code(self, ai_name=None):
        """Scan code on screen and prepare for AI analysis"""
        try:
            # Check if we have an API key
            if not self.api_key:
                return "I need an API key to send the code to an AI service. Please add your API key to the .env.local file."
            
            # Take screenshot
            screenshot_path = self.take_screenshot()
            if not screenshot_path:
                return "Failed to take screenshot. Please try again."
            
            # Use specified AI or default, ensuring it's lowercase
            ai_to_use = (ai_name.lower() if ai_name else self.default_ai).strip()
            
            # Normalize AI name (handle 'gpt' alias)
            if ai_to_use == "gpt":
                ai_to_use = "chatgpt"
            
            # Check if AI service is supported
            if ai_to_use not in self.config["supported_ais"]:
                supported_list = '", "'.join(self.config["supported_ais"])
                return f"Sorry, '{ai_to_use}' is not supported. Please choose from: \"{supported_list}\""
            
            # Prepare response message
            response = f"I've taken a screenshot of your code and saved it to {screenshot_path}. "
            
            # Call the appropriate preparation method
            prepare_method = getattr(self, f"_prepare_for_{ai_to_use}", None)
            if prepare_method:
                response += prepare_method(screenshot_path)
            else:
                response += f"I'll send it to {ai_to_use}, but I don't have specific integration for this AI. "
                response += f"You can find the screenshot at {screenshot_path}"
            
            return response
            
        except Exception as e:
            logger.error(f"Error in scan_code: {e}")
            return f"An error occurred while scanning the code: {str(e)}"
    
    def _prepare_for_ai(self, ai_name, url, screenshot_path):
        """Generic method to prepare screenshot for any AI service"""
        try:
            # Open AI service in browser
            if not webbrowser.open(url):
                raise Exception(f"Failed to open {ai_name} in browser")
            
            # Wait for the page to load
            time.sleep(self.config["wait_time"])
            
            return f"I've opened {ai_name} in your browser. You can upload the screenshot to analyze your code."
        except Exception as e:
            logger.error(f"Error preparing for {ai_name}: {e}")
            return f"I encountered an error opening {ai_name}. You can manually visit {url} and upload the screenshot."
    
    def _prepare_for_gemini(self, screenshot_path):
        """Prepare screenshot for Gemini AI"""
        return self._prepare_for_ai("Gemini", "https://gemini.google.com/", screenshot_path)
    
    def _prepare_for_chatgpt(self, screenshot_path):
        """Prepare screenshot for ChatGPT"""
        return self._prepare_for_ai("ChatGPT", "https://chat.openai.com/", screenshot_path)
    
    def _prepare_for_claude(self, screenshot_path):
        """Prepare screenshot for Claude AI"""
        return self._prepare_for_ai("Claude", "https://claude.ai/", screenshot_path)
    
    def _prepare_for_bard(self, screenshot_path):
        """Prepare screenshot for Google Bard"""
        return self._prepare_for_ai("Bard", "https://bard.google.com/", screenshot_path)

# Example usage
if __name__ == "__main__":
    # Create instance with default settings
    scanner = CodeScanner()
    
    # Example: Scan code with default AI (Gemini)
    print("\nScanning with default AI...")
    result = scanner.scan_code()
    print(result)
    
    # Example: Scan code with specific AI
    print("\nScanning with ChatGPT...")
    result = scanner.scan_code("chatgpt")
    print(result)
    
    # Example: Error handling for unsupported AI
    print("\nTesting error handling...")
    result = scanner.scan_code("unsupported_ai")
    print(result)
    
    # Example: List supported AIs
    print("\nSupported AI services:")
    print('", "'.join(scanner.config["supported_ais"]))