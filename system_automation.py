"""
System Automation Module
Handles system commands, application launching, and file operations
"""

import os
import subprocess
import webbrowser
import platform
from datetime import datetime
import json

class SystemAutomation:
    def __init__(self):
        self.system_os = platform.system().lower()
        
        # Application paths for different operating systems
        self.app_paths = {
            'windows': {
                'vscode': ['code', 'Code.exe'],
                'chrome': ['chrome', 'chrome.exe', 'google-chrome'],
                'edge': ['msedge', 'msedge.exe'],
                'explorer': ['explorer', 'explorer.exe'],
                'youtube_music': ['youtube-music', 'YouTubeMusic.exe'],
                'github_desktop': ['github-desktop', 'GitHubDesktop.exe'],
                'gmail': 'https://gmail.com',
                'youtube': 'https://youtube.com',
                'google_classroom': 'https://classroom.google.com',
                'cursor': ['cursor', 'cursor.exe'],
                'microsoft_store': ['ms-windows-store:', 'Microsoft Store'],
                'control_panel': ['control', 'control.exe'],
                'copilot': ['copilot', 'Microsoft Copilot']
            },
            'darwin': {  # macOS
                'vscode': ['code', 'Visual Studio Code'],
                'chrome': ['google-chrome', 'Google Chrome'],
                'edge': ['microsoft-edge', 'Microsoft Edge'],
                'explorer': ['finder', 'Finder'],
                'youtube_music': ['youtube-music', 'YouTube Music'],
                'github_desktop': ['github-desktop', 'GitHub Desktop'],
                'gmail': 'https://gmail.com',
                'youtube': 'https://youtube.com',
                'google_classroom': 'https://classroom.google.com',
                'cursor': ['cursor', 'Cursor'],
                'microsoft_store': 'https://apps.apple.com',
                'control_panel': ['system-preferences', 'System Preferences'],
                'copilot': 'https://copilot.microsoft.com'
            },
            'linux': {
                'vscode': ['code', 'code-insiders'],
                'chrome': ['google-chrome', 'google-chrome-stable', 'chromium'],
                'edge': ['microsoft-edge', 'microsoft-edge-stable'],
                'explorer': ['nautilus', 'dolphin', 'thunar', 'pcmanfm'],
                'youtube_music': ['youtube-music'],
                'github_desktop': ['github-desktop'],
                'gmail': 'https://gmail.com',
                'youtube': 'https://youtube.com',
                'google_classroom': 'https://classroom.google.com',
                'cursor': ['cursor'],
                'microsoft_store': 'https://snapcraft.io',
                'control_panel': ['gnome-control-center', 'systemsettings5'],
                'copilot': 'https://copilot.microsoft.com'
            }
        }
        
        # Command patterns for different languages
        self.command_patterns = {
            'en': {
                'open_app': ['open', 'launch', 'start', 'run'],
                'close_app': ['close', 'quit', 'exit', 'terminate'],
                'search': ['search', 'find', 'look for', 'google'],
                'folder': ['folder', 'directory', 'open folder'],
                'file': ['file', 'open file'],
                'website': ['website', 'site', 'web', 'browse'],
                'time': ['time', 'clock', 'what time'],
                'date': ['date', 'today', 'calendar'],
                'weather': ['weather', 'temperature', 'forecast'],
                'calculation': ['calculate', 'compute', 'math', 'plus', 'minus', 'multiply', 'divide']
            },
            'hi': {
                'open_app': ['खोलो', 'चलाओ', 'शुरू करो', 'स्टार्ट करो'],
                'close_app': ['बंद करो', 'बाहर निकलो', 'समाप्त करो'],
                'search': ['खोजो', 'सर्च करो', 'ढूंढो', 'गूगल करो'],
                'folder': ['फोल्डर', 'फोल्डर खोलो'],
                'file': ['फाइल', 'फाइल खोलो'],
                'website': ['वेबसाइट', 'साइट', 'वेब', 'ब्राउज़ करो'],
                'time': ['समय', 'वक्त', 'टाइम', 'क्या समय'],
                'date': ['तारीख', 'आज', 'दिनांक'],
                'weather': ['मौसम', 'तापमान', 'वेदर'],
                'calculation': ['गणना करो', 'हिसाब करो', 'जोड़ो', 'घटाओ', 'गुणा करो', 'भाग करो']
            }
        }
        
        print("System automation initialized")
    
    def handle_command(self, command, language='en'):
        """Handle system commands"""
        command_lower = command.lower()
        
        # Check different command types
        if self._is_app_command(command_lower, language):
            return self._handle_app_command(command_lower, language)
        elif self._is_search_command(command_lower, language):
            return self._handle_search_command(command_lower, language)
        elif self._is_folder_command(command_lower, language):
            return self._handle_folder_command(command_lower, language)
        elif self._is_time_command(command_lower, language):
            return self._handle_time_command(language)
        elif self._is_date_command(command_lower, language):
            return self._handle_date_command(language)
        elif self._is_calculation_command(command_lower, language):
            return self._handle_calculation_command(command_lower, language)
        
        return None
    
    def _is_app_command(self, command, language):
        """Check if command is for opening an application"""
        patterns = self.command_patterns.get(language, self.command_patterns['en'])
        open_patterns = patterns['open_app']
        
        app_names = ['vscode', 'chrome', 'edge', 'explorer', 'youtube', 'github', 'gmail', 'classroom', 'cursor', 'store', 'control', 'copilot']
        
        return any(pattern in command for pattern in open_patterns) and any(app in command for app in app_names)
    
    def _handle_app_command(self, command, language):
        """Handle application launch commands"""
        try:
            app_launched = False
            
            # Map command to application
            if any(word in command for word in ['vscode', 'vs code', 'visual studio']):
                app_launched = self._launch_app('vscode')
            elif any(word in command for word in ['chrome', 'google chrome']):
                app_launched = self._launch_app('chrome')
            elif any(word in command for word in ['edge', 'microsoft edge']):
                app_launched = self._launch_app('edge')
            elif any(word in command for word in ['explorer', 'files', 'file manager']):
                app_launched = self._launch_app('explorer')
            elif any(word in command for word in ['youtube music', 'music']):
                app_launched = self._launch_app('youtube_music')
            elif any(word in command for word in ['github', 'github desktop']):
                app_launched = self._launch_app('github_desktop')
            elif any(word in command for word in ['gmail', 'email']):
                app_launched = self._open_website(self.app_paths[self.system_os]['gmail'])
            elif any(word in command for word in ['youtube', 'videos']):
                app_launched = self._open_website(self.app_paths[self.system_os]['youtube'])
            elif any(word in command for word in ['classroom', 'google classroom']):
                app_launched = self._open_website(self.app_paths[self.system_os]['google_classroom'])
            elif any(word in command for word in ['cursor', 'cursor ide']):
                app_launched = self._launch_app('cursor')
            elif any(word in command for word in ['store', 'microsoft store', 'app store']):
                app_launched = self._launch_app('microsoft_store')
            elif any(word in command for word in ['control panel', 'settings']):
                app_launched = self._launch_app('control_panel')
            elif any(word in command for word in ['copilot', 'microsoft copilot']):
                app_launched = self._launch_app('copilot')
            
            if app_launched:
                if language == 'hi':
                    return {
                        'message': "सर, एप्लिकेशन लॉन्च किया गया है।",
                        'language': 'hi'
                    }
                else:
                    return {
                        'message': "Application launched successfully, sir.",
                        'language': 'en'
                    }
            else:
                if language == 'hi':
                    return {
                        'message': "माफ़ करें सर, एप्लिकेशन लॉन्च नहीं कर सका।",
                        'language': 'hi'
                    }
                else:
                    return {
                        'message': "I'm sorry, sir. I couldn't launch that application.",
                        'language': 'en'
                    }
        
        except Exception as e:
            print(f"Error launching application: {e}")
            if language == 'hi':
                return {
                    'message': f"एप्लिकेशन लॉन्च करने में त्रुटि: {str(e)}",
                    'language': 'hi'
                }
            else:
                return {
                    'message': f"Error launching application: {str(e)}",
                    'language': 'en'
                }
    
    def _launch_app(self, app_name):
        """Launch an application"""
        try:
            app_info = self.app_paths.get(self.system_os, {}).get(app_name)
            
            if isinstance(app_info, str):
                if app_info.startswith('http'):
                    return self._open_website(app_info)
                else:
                    return self._execute_command(app_info)
            elif isinstance(app_info, list):
                for app_path in app_info:
                    try:
                        if self._execute_command(app_path):
                            return True
                    except:
                        continue
            
            return False
        
        except Exception as e:
            print(f"Error launching app {app_name}: {e}")
            return False
    
    def _execute_command(self, command):
        """Execute a system command"""
        try:
            if self.system_os == 'windows':
                subprocess.Popen(command, shell=True)
            else:
                subprocess.Popen(command.split())
            return True
        except Exception as e:
            print(f"Command execution error: {e}")
            return False
    
    def _open_website(self, url):
        """Open a website in the default browser"""
        try:
            webbrowser.open(url)
            return True
        except Exception as e:
            print(f"Website opening error: {e}")
            return False
    
    def _is_search_command(self, command, language):
        """Check if command is for web search"""
        patterns = self.command_patterns.get(language, self.command_patterns['en'])
        return any(pattern in command for pattern in patterns['search'])
    
    def _handle_search_command(self, command, language):
        """Handle web search commands"""
        try:
            # Extract search query
            patterns = self.command_patterns.get(language, self.command_patterns['en'])
            search_terms = patterns['search']
            
            query = command
            for term in search_terms:
                query = query.replace(term, '').strip()
            
            if query:
                search_url = f"https://www.google.com/search?q={query}"
                webbrowser.open(search_url)
                
                if language == 'hi':
                    return {
                        'message': f"सर, '{query}' के लिए खोज परिणाम खोले गए हैं।",
                        'language': 'hi'
                    }
                else:
                    return {
                        'message': f"Search results for '{query}' opened, sir.",
                        'language': 'en'
                    }
            else:
                if language == 'hi':
                    return {
                        'message': "सर, कृपया खोजने के लिए कुछ बताएं।",
                        'language': 'hi'
                    }
                else:
                    return {
                        'message': "Please specify what you'd like to search for, sir.",
                        'language': 'en'
                    }
        
        except Exception as e:
            print(f"Search error: {e}")
            return None
    
    def _is_folder_command(self, command, language):
        """Check if command is for opening folders"""
        patterns = self.command_patterns.get(language, self.command_patterns['en'])
        return any(pattern in command for pattern in patterns['folder'])
    
    def _handle_folder_command(self, command, language):
        """Handle folder operations (VS Code integration)"""
        try:
            # For now, open current directory in VS Code
            subprocess.Popen(['code', '.'])
            
            if language == 'hi':
                return {
                    'message': "सर, वर्तमान फोल्डर VS Code में खोला गया है।",
                    'language': 'hi'
                }
            else:
                return {
                    'message': "Current folder opened in VS Code, sir.",
                    'language': 'en'
                }
        
        except Exception as e:
            print(f"Folder operation error: {e}")
            return None
    
    def _is_time_command(self, command, language):
        """Check if command is asking for time"""
        patterns = self.command_patterns.get(language, self.command_patterns['en'])
        return any(pattern in command for pattern in patterns['time'])
    
    def _handle_time_command(self, language):
        """Handle time requests"""
        current_time = datetime.now()
        
        if language == 'hi':
            return {
                'message': f"सर, वर्तमान समय {current_time.strftime('%H:%M')} है।",
                'language': 'hi'
            }
        else:
            return {
                'message': f"The current time is {current_time.strftime('%I:%M %p')}, sir.",
                'language': 'en'
            }
    
    def _is_date_command(self, command, language):
        """Check if command is asking for date"""
        patterns = self.command_patterns.get(language, self.command_patterns['en'])
        return any(pattern in command for pattern in patterns['date'])
    
    def _handle_date_command(self, language):
        """Handle date requests"""
        current_date = datetime.now()
        
        if language == 'hi':
            return {
                'message': f"सर, आज की तारीख {current_date.strftime('%d %B %Y')} है।",
                'language': 'hi'
            }
        else:
            return {
                'message': f"Today's date is {current_date.strftime('%B %d, %Y')}, sir.",
                'language': 'en'
            }
    
    def _is_calculation_command(self, command, language):
        """Check if command is for calculations"""
        patterns = self.command_patterns.get(language, self.command_patterns['en'])
        return any(pattern in command for pattern in patterns['calculation'])
    
    def _handle_calculation_command(self, command, language):
        """Handle simple calculations"""
        try:
            # Simple math operations
            import re
            
            # Extract numbers and operators
            numbers = re.findall(r'\d+\.?\d*', command)
            
            if 'plus' in command or 'add' in command or '+' in command or 'जोड़' in command:
                if len(numbers) >= 2:
                    result = float(numbers[0]) + float(numbers[1])
                    if language == 'hi':
                        return {
                            'message': f"सर, {numbers[0]} और {numbers[1]} का योग {result} है।",
                            'language': 'hi'
                        }
                    else:
                        return {
                            'message': f"The sum of {numbers[0]} and {numbers[1]} is {result}, sir.",
                            'language': 'en'
                        }
            
            elif 'minus' in command or 'subtract' in command or '-' in command or 'घटा' in command:
                if len(numbers) >= 2:
                    result = float(numbers[0]) - float(numbers[1])
                    if language == 'hi':
                        return {
                            'message': f"सर, {numbers[0]} से {numbers[1]} घटाने पर {result} मिलता है।",
                            'language': 'hi'
                        }
                    else:
                        return {
                            'message': f"{numbers[0]} minus {numbers[1]} equals {result}, sir.",
                            'language': 'en'
                        }
            
            # Default fallback
            if language == 'hi':
                return {
                    'message': "सर, कृपया एक स्पष्ट गणना बताएं।",
                    'language': 'hi'
                }
            else:
                return {
                    'message': "Please provide a clear calculation, sir.",
                    'language': 'en'
                }
        
        except Exception as e:
            print(f"Calculation error: {e}")
            return None
