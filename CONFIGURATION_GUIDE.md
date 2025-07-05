# 🔧 JARVIS Configuration Guide

This guide explains how to configure JARVIS using the new centralized `config.json` system.

## 📋 Overview

JARVIS now uses a centralized configuration system that stores all settings in `config.json`. This provides:

- ✅ **Centralized Management**: All settings in one place
- ✅ **Easy Customization**: Simple JSON format
- ✅ **Security**: Sensitive data protected by .gitignore
- ✅ **Flexibility**: Easy to modify without code changes

## 🚀 Quick Setup

### 1. Run Configuration Setup
```bash
python src/utils/config_setup.py
```

This interactive tool will help you configure:
- GitHub settings
- Speech settings
- System settings
- Password

### 2. Manual Configuration
Edit `config.json` directly:

```json
{
  "authentication": {
    "password": "your-password",
    "max_login_attempts": 3
  },
  "github": {
    "token": "ghp_your_github_token_here",
    "username": "your-github-username"
  },
  "speech": {
    "rate": 250
  },
  "system": {
    "wake_word": "arise",
    "sleep_timeout": 4
  }
}
```

## 📁 Configuration Structure

### Authentication
```json
"authentication": {
  "password": "scientificoder",
  "max_login_attempts": 3
}
```

### GitHub Integration
```json
"github": {
  "token": "YOUR_GITHUB_TOKEN_HERE",
  "username": "YOUR_GITHUB_USERNAME_HERE",
  "api_base_url": "https://api.github.com"
}
```

### Speech Settings
```json
"speech": {
  "rate": 250,
  "voice_id": "default",
  "language": "en-in"
}
```

### System Settings
```json
"system": {
  "sleep_timeout": 4,
  "wake_word": "arise",
  "debug_mode": false
}
```

### Feature Toggles
```json
"features": {
  "github_enabled": true,
  "focus_mode_enabled": true,
  "alarm_enabled": true,
  "whatsapp_enabled": true
}
```

### API Keys
```json
"api_keys": {
  "wolframalpha": "YOUR_WOLFRAMALPHA_KEY_HERE",
  "news_api": "YOUR_NEWS_API_KEY_HERE",
  "weather_api": "YOUR_WEATHER_API_KEY_HERE"
}
```

## 🔧 Configuration Methods

### Method 1: Interactive Setup (Recommended)
```bash
python src/utils/config_setup.py
```

### Method 2: Direct JSON Editing
Edit `config.json` with your preferred text editor.

### Method 3: Programmatic Access
```python
from src.utils.config_manager import config

# Get values
password = config.get_password()
speech_rate = config.get_speech_rate()
wake_word = config.get_wake_word()

# Set values
config.set('speech.rate', 300)
config.set('system.wake_word', 'jarvis')
config.save_config()
```

## 🔐 Security Features

### Protected Files
The following files are automatically ignored by Git:
- `config.json` - Main configuration
- `src/data/github_token.txt` - Legacy GitHub token
- `src/data/github_username.txt` - Legacy GitHub username
- `src/data/password.txt` - Legacy password

### Best Practices
1. **Never commit sensitive data** to version control
2. **Use strong passwords** for authentication
3. **Rotate API tokens** regularly
4. **Keep config.json secure** on your local machine

## 🎯 Common Configuration Tasks

### Change Wake Word
```bash
# Method 1: Interactive
python src/utils/config_setup.py
# Choose option 4 → option 1

# Method 2: Direct edit
# Edit config.json: "system.wake_word": "jarvis"
```

### Adjust Speech Speed
```bash
# Method 1: Interactive
python src/utils/config_setup.py
# Choose option 3

# Method 2: Direct edit
# Edit config.json: "speech.rate": 300
```

### Setup GitHub
```bash
# Method 1: Interactive
python src/utils/config_setup.py
# Choose option 2

# Method 2: Direct edit
# Edit config.json with your GitHub token and username
```

### Change Password
```bash
# Method 1: Interactive
python src/utils/config_setup.py
# Choose option 5

# Method 2: Voice command
# Say "change password" to JARVIS
```

## 🔄 Migration from Legacy Files

If you have existing configuration files, the system will automatically migrate:

### Legacy Files → Config.json
- `src/data/password.txt` → `config.json.authentication.password`
- `src/data/github_token.txt` → `config.json.github.token`
- `src/data/github_username.txt` → `config.json.github.username`

### Automatic Migration
The config manager will:
1. Check for legacy files
2. Import values to config.json
3. Preserve existing settings
4. Continue using new system

## 🛠️ Troubleshooting

### Issue: "Config file not found"
**Solution**: Run the setup utility:
```bash
python src/utils/config_setup.py
```

### Issue: "Invalid JSON format"
**Solution**: Check config.json syntax:
```bash
python -m json.tool config.json
```

### Issue: "Permission denied"
**Solution**: Check file permissions:
```bash
# Windows
icacls config.json

# Linux/Mac
ls -la config.json
```

### Issue: "GitHub token not working"
**Solution**: 
1. Verify token has correct permissions
2. Check token format (starts with `ghp_`)
3. Regenerate token if needed

## 📊 Configuration Validation

### Required Fields
- `authentication.password`
- `speech.rate`
- `system.wake_word`
- `system.sleep_timeout`

### Optional Fields
- `github.token` (for GitHub features)
- `github.username` (for GitHub features)
- `api_keys.*` (for external services)

### Validation Script
```bash
python -c "
from src.utils.config_manager import config
print('✅ Config loaded successfully')
print(f'Speech rate: {config.get_speech_rate()}')
print(f'Wake word: {config.get_wake_word()}')
"
```

## 🎉 Benefits

### For Users
- ✅ **Easy Setup**: Interactive configuration tool
- ✅ **Centralized Settings**: All config in one place
- ✅ **Secure**: Sensitive data protected
- ✅ **Flexible**: Easy to customize

### For Developers
- ✅ **Clean Code**: No hardcoded values
- ✅ **Maintainable**: Centralized configuration
- ✅ **Extensible**: Easy to add new settings
- ✅ **Type Safe**: Structured JSON format

## 📝 Example Configurations

### Minimal Configuration
```json
{
  "authentication": {"password": "jarvis123"},
  "speech": {"rate": 250},
  "system": {"wake_word": "arise", "sleep_timeout": 4}
}
```

### Full Configuration
```json
{
  "authentication": {
    "password": "secure_password_123",
    "max_login_attempts": 3
  },
  "github": {
    "token": "ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    "username": "your-username"
  },
  "speech": {
    "rate": 250,
    "voice_id": "default",
    "language": "en-in"
  },
  "system": {
    "sleep_timeout": 4,
    "wake_word": "arise",
    "debug_mode": false
  },
  "features": {
    "github_enabled": true,
    "focus_mode_enabled": true,
    "alarm_enabled": true,
    "whatsapp_enabled": true
  }
}
```

---

**Ready to configure JARVIS?** Run `python src/utils/config_setup.py` to get started! 🚀 