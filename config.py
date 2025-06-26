"""
Configuration settings for Jarvis AI
"""

import os

class Config:
    """Configuration class for Jarvis AI"""
    
    def __init__(self):
        # API Configuration
        self.OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
        self.WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")
        
        # Voice Configuration
        self.VOICE_RECOGNITION_TIMEOUT = 1
        self.VOICE_PHRASE_TIME_LIMIT = 5
        self.TTS_RATE = 160
        self.TTS_VOLUME = 0.9
        
        # Wake Words
        self.WAKE_WORDS_EN = ['jarvis', 'hey jarvis', 'hello jarvis']
        self.WAKE_WORDS_HI = ['जार्विस', 'हे जार्विस', 'हैलो जार्विस']
        
        # GUI Configuration
        self.WINDOW_WIDTH = 1200
        self.WINDOW_HEIGHT = 800
        self.ANIMATION_SPEED = 50  # milliseconds
        
        # Colors - Iron Man Theme
        self.COLORS = {
            'bg': '#000000',
            'primary': '#00BFFF',
            'secondary': '#1E90FF',
            'accent': '#00CED1',
            'text': '#FFFFFF',
            'text_secondary': '#B0C4DE',
            'danger': '#FF4500',
            'success': '#32CD32',
            'warning': '#FFD700'
        }
        
        # Application Paths
        self.APP_PATHS = {
            'windows': {
                'vscode': 'code',
                'chrome': 'chrome',
                'edge': 'msedge',
                'explorer': 'explorer',
                'youtube_music': 'youtube-music',
                'github_desktop': 'github-desktop',
                'cursor': 'cursor',
                'microsoft_store': 'ms-windows-store:',
                'control_panel': 'control',
                'copilot': 'copilot'
            },
            'darwin': {
                'vscode': 'code',
                'chrome': 'google-chrome',
                'edge': 'microsoft-edge',
                'explorer': 'finder',
                'youtube_music': 'youtube-music',
                'github_desktop': 'github-desktop',
                'cursor': 'cursor',
                'microsoft_store': 'open https://apps.apple.com',
                'control_panel': 'system-preferences',
                'copilot': 'open https://copilot.microsoft.com'
            },
            'linux': {
                'vscode': 'code',
                'chrome': 'google-chrome',
                'edge': 'microsoft-edge',
                'explorer': 'nautilus',
                'youtube_music': 'youtube-music',
                'github_desktop': 'github-desktop',
                'cursor': 'cursor',
                'microsoft_store': 'xdg-open https://snapcraft.io',
                'control_panel': 'gnome-control-center',
                'copilot': 'xdg-open https://copilot.microsoft.com'
            }
        }
        
        # Language Configuration
        self.SUPPORTED_LANGUAGES = ['en', 'hi']
        self.DEFAULT_LANGUAGE = 'en'
        
        # System Configuration
        self.MAX_CONVERSATION_HISTORY = 20
        self.RESPONSE_TIMEOUT = 30
        
        # Debug Configuration
        self.DEBUG_MODE = os.getenv("DEBUG", "false").lower() == "true"
        self.LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
        
        print("Configuration loaded successfully")
    
    def get_color(self, color_name):
        """Get color by name"""
        return self.COLORS.get(color_name, '#FFFFFF')
    
    def get_app_path(self, app_name, os_type='windows'):
        """Get application path for specific OS"""
        return self.APP_PATHS.get(os_type, {}).get(app_name, app_name)
    
    def is_debug_mode(self):
        """Check if debug mode is enabled"""
        return self.DEBUG_MODE
    
    def get_wake_words(self, language='en'):
        """Get wake words for specific language"""
        if language == 'hi':
            return self.WAKE_WORDS_HI
        else:
            return self.WAKE_WORDS_EN
