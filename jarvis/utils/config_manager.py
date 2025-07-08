import json
import os
import logging
from pathlib import Path

# Define default logging configuration
DEFAULT_LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s [%(levelname)s] %(name)s: %(message)s'
        },
    },
    'handlers': {
        'default': {
            'level': 'INFO',
            'formatter': 'standard',
            'class': 'logging.StreamHandler',
        },
        'file': {
            'level': 'DEBUG',
            'formatter': 'standard',
            'class': 'logging.FileHandler',
            'filename': 'jarvis.log',
            'mode': 'a',
        },
    },
    'loggers': {
        '': {  # Root logger
            'handlers': ['default', 'file'],
            'level': 'INFO',
            'propagate': True
        },
        'jarvis_main': {
            'handlers': ['default', 'file'],
            'level': 'INFO',
            'propagate': False
        },
        'code_scanner_feature': {
            'handlers': ['default', 'file'],
            'level': 'INFO',
            'propagate': False
        },
        'github_repo_feature': {
            'handlers': ['default', 'file'],
            'level': 'INFO',
            'propagate': False
        },
        'voice_biometrics_feature': {
            'handlers': ['default', 'file'],
            'level': 'INFO',
            'propagate': False
        }
    }
}

class ConfigManager:
    """Manages configuration loading and access throughout JARVIS"""
    
    def __init__(self, config_path=None):
        if config_path is None:
            # Check for environment variable first
            config_path = os.environ.get('JARVIS_CONFIG_PATH', 'jarvis/config/config.json')
        self.config_path = config_path
        self.config = self.load_config()
    
    def load_config(self):
        """Load configuration from JSON file"""
        try:
            with open(self.config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Config file {self.config_path} not found. Creating default config...")
            self.create_default_config()
            return self.load_config()
        except json.JSONDecodeError as e:
            print(f"Error parsing config file: {e}")
            return self.get_default_config()
    
    def create_default_config(self):
        """Create default configuration file"""
        default_config = self.get_default_config()
        with open(self.config_path, 'w') as f:
            json.dump(default_config, f, indent=2)
        print(f"Default config created at {self.config_path}")
    
    def get_default_config(self):
        """Get default configuration"""
        return {
            "authentication": {
                "password": "scientificoder",
                "max_login_attempts": 3
            },
            "github": {
                "token": "YOUR_GITHUB_TOKEN_HERE",
                "username": "YOUR_GITHUB_USERNAME_HERE",
                "api_base_url": "https://api.github.com"
            },
            "speech": {
                "rate": 250,
                "voice_id": "default",
                "language": "en-in"
            },
            "system": {
                "sleep_timeout": 4,
                "wake_word": "arise",
                "debug_mode": False
            },
            "paths": {
                "data_directory": "jarvis/config",
                "media_directory": "jarvis/media",
                "test_directory": "jarvis/tests"
            },
            "features": {
                "github_enabled": True,
                "focus_mode_enabled": True,
                "alarm_enabled": True,
                "whatsapp_enabled": True
            },
            "api_keys": {
                "wolframalpha": "YOUR_WOLFRAMALPHA_KEY_HERE",
                "news_api": "YOUR_NEWS_API_KEY_HERE",
                "weather_api": "YOUR_WEATHER_API_KEY_HERE"
            }
        }
    
    def get(self, key_path, default=None):
        """Get configuration value using dot notation (e.g., 'github.token')"""
        keys = key_path.split('.')
        value = self.config
        
        try:
            for key in keys:
                value = value[key]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key_path, value):
        """Set configuration value using dot notation"""
        keys = key_path.split('.')
        config = self.config
        
        # Navigate to the parent of the target key
        for key in keys[:-1]:
            if key not in config:
                config[key] = {}
            config = config[key]
        
        # Set the value
        config[keys[-1]] = value
    
    def save_config(self):
        """Save current configuration to file"""
        try:
            with open(self.config_path, 'w') as f:
                json.dump(self.config, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def update_config(self, updates):
        """Update multiple configuration values"""
        for key_path, value in updates.items():
            self.set(key_path, value)
        return self.save_config()
    
    def get_password(self):
        """Get authentication password"""
        return self.get('authentication.password', 'scientificoder')
    
    def get_github_token(self):
        """Get GitHub token"""
        return self.get('github.token')
    
    def get_github_username(self):
        """Get GitHub username"""
        return self.get('github.username')
    
    def get_speech_rate(self):
        """Get speech rate"""
        return self.get('speech.rate', 250)
    
    def get_wake_word(self):
        """Get wake word"""
        return self.get('system.wake_word', 'arise')
    
    def get_sleep_timeout(self):
        """Get sleep timeout"""
        return self.get('system.sleep_timeout', 4)
    
    def is_debug_mode(self):
        """Check if debug mode is enabled"""
        return self.get('system.debug_mode', False)
    
    def is_feature_enabled(self, feature_name):
        """Check if a feature is enabled"""
        return self.get(f'features.{feature_name}_enabled', True)

# Global config instance
config = ConfigManager()