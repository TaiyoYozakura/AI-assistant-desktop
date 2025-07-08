# 🚀 JARVIS Features

This directory contains additional features that extend JARVIS A.I.'s capabilities.

## 📁 Available Features

### 🔊 Enhanced Voice Recognition

**File**: `enhanced_voice_recognition.py`

An advanced voice recognition system that improves JARVIS's ability to understand commands in various environments.

#### 🎯 Features

- **Noise Reduction**: Filters out background noise for better recognition
- **Offline Mode**: Works without internet using Sphinx
- **Online Fallback**: Uses Google's speech recognition when available
- **Context Awareness**: Improves accuracy based on command history
- **Dynamic Calibration**: Adapts to your voice and environment

#### 🎤 Voice Commands

| Command | Description |
|---------|-------------|
| `enable noise reduction` | Activates background noise filtering |
| `switch to offline mode` | Uses local speech processing |
| `calibrate voice recognition` | Adjusts to current environment |

### 🧠 Advanced AI Integration

**File**: `advanced_ai_integration.py`

Integrates more sophisticated AI capabilities for natural conversations and advanced processing.

#### 🎯 Features

- **Natural Conversations**: Engage in more human-like dialogue (requires LLM API key)
- **Context Awareness**: Maintains conversation context
- **Sentiment Analysis**: Detects emotion in text and speech
- **Configurable Models**: Switch between different AI models
- **Offline Fallback**: Works without internet connection
- **API Integration**: Uses your LLM API key from `.env.local` file

#### 🔧 Setup Instructions

1. **LLM API Key**
   ```
   1. Obtain an API key from your preferred LLM provider (e.g., OpenAI)
   2. Add your API key to the .env.local file in the project root
   3. Format: LLM_API_KEY=your_actual_api_key_here
   ```

#### 🎤 Voice Commands

| Command | Description |
|---------|-------------|
| `have a conversation about [topic]` | Engages in natural dialogue |
| `analyze sentiment in [text]` | Performs sentiment analysis |
| `switch AI model to [model]` | Changes the active AI model |

### 📧 Email Integration

**File**: `email_integration.py`

Allows JARVIS to check, read, and send emails through voice commands.

#### 🎯 Features

- **Email Checking**: Reads recent emails from your inbox
- **Email Sending**: Composes and sends emails via voice
- **Email Search**: Finds emails from specific senders
- **Email Management**: Mark emails as read/unread

#### 🎤 Voice Commands

| Command | Description |
|---------|-------------|
| `check my emails` | Reads recent emails from inbox |
| `send email to [contact]` | Composes and sends a new email |
| `read email from [sender]` | Reads emails from specific sender |
| `mark email as read` | Marks emails as read |

### 🔐 Voice Biometrics

**File**: `voice_biometrics.py`

Enables secure authentication using voice patterns instead of passwords.

#### 🎯 Features

- **Voice Enrollment**: Creates your unique voice profile
- **Voice Authentication**: Verifies your identity by voice
- **Multi-User Support**: Handles multiple user profiles
- **Security Measures**: Prevents replay attacks

#### 🎤 Voice Commands

| Command | Description |
|---------|-------------|
| `enroll my voice` | Starts voice profile creation |
| `add new voice profile` | Alternative enrollment command |
| `verify my voice` | Performs voice authentication |
| `authenticate with voice` | Alternative authentication command |

### 🏠 Smart Home Control

**File**: `smart_home_control.py`

Allows JARVIS to control smart home devices through voice commands.

#### 🎯 Features

- **Device Discovery**: Finds smart devices on your network
- **Lighting Control**: Turn on/off and dim smart lights
- **Climate Control**: Adjust thermostats and temperature
- **Multi-Platform Support**: Works with major smart home systems

#### 🎤 Voice Commands

| Command | Description |
|---------|-------------|
| `discover devices` | Scans for available smart devices |
| `turn on [device]` | Activates specified device |
| `turn off [device]` | Deactivates specified device |
| `dim [device] to [level]` | Adjusts light brightness |
| `set temperature to [value]` | Adjusts thermostat |

### 💻 Cross-Platform Compatibility

**File**: `cross_platform_compatibility.py`

Enables JARVIS to run seamlessly across Windows, macOS, and Linux operating systems.

#### 🎯 Features

- **Multi-OS Support**: Works on Windows, macOS, and Linux
- **Adaptive Paths**: Uses correct file paths for each OS
- **Command Translation**: Converts between OS-specific commands
- **Dependency Management**: Handles OS-specific dependencies

#### 🎤 Voice Commands

| Command | Description |
|---------|-------------|
| `check platform compatibility` | Verifies system compatibility |
| `system information` | Displays OS and hardware details |
| `shutdown system` | Works across all supported platforms |

### 🔗 GitHub Repository Manager

**File**: `github_repo.py`

A voice-controlled GitHub repository creation and management system that allows you to create repositories, check if they exist, and automatically open them in VS Code.

#### 🎯 Features

- **Voice Command Creation**: Create GitHub repositories using voice commands
- **Confirmation System**: Voice confirmation before creating repositories
- **Repository Existence Check**: Automatically detects if repository already exists
- **VS Code Integration**: Opens repositories directly in VS Code
- **Privacy Options**: Choose between public and private repositories
- **Local Cloning**: Automatically clones repositories to local machine
- **Token Management**: Secure storage of GitHub credentials

#### 🎤 Voice Commands

| Command | Description |
|---------|-------------|
| `create github repository [name]` | Create a new GitHub repository |
| `create github repo [name]` | Create a new GitHub repository |
| `make github repository [name]` | Create a new GitHub repository |

#### 🔧 Setup Instructions

1. **GitHub Personal Access Token**
   ```
   1. Go to GitHub.com → Settings → Developer settings → Personal access tokens
   2. Click "Generate new token"
   3. Select "repo" permissions
   4. Copy the generated token
   ```

2. **First Time Setup**
   ```
   - Run JARVIS and say "create github repository"
   - Enter your GitHub username when prompted
   - Enter your GitHub Personal Access Token when prompted
   - Credentials will be saved for future use
   ```

3. **VS Code Installation**
   ```
   - Install Visual Studio Code
   - Ensure 'code' command is available in PATH
   - Or install VS Code Insiders for 'code-insiders' command
   ```

#### 📋 Usage Examples

**Creating a New Repository:**
```
User: "Jarvis, create github repository my calculator app"
JARVIS: "What would you like to name your GitHub repository?"
User: "my calculator app"
JARVIS: "Repository name extracted: my_calculator_app"
JARVIS: "Do you want to create a new GitHub repository named my_calculator_app? Say confirm or reject"
User: "confirm"
JARVIS: "Should the repository be private? Say confirm for private, reject for public"
User: "reject"
JARVIS: "Creating my_calculator_app as public repository"
JARVIS: "Repository my_calculator_app created successfully"
JARVIS: "Cloning repository to local machine"
JARVIS: "Repository my_calculator_app opened in VS Code"
```

**Opening Existing Repository:**
```
User: "Jarvis, create github repository existing project"
JARVIS: "Checking if repository existing_project already exists"
JARVIS: "Repository existing_project already exists. Opening it in VS Code."
JARVIS: "Cloning repository to local machine"
JARVIS: "Opened existing_project in VS Code"
```

#### 🔐 Security Features

- **Token Storage**: GitHub tokens stored securely in `src/data/github_token.txt`
- **Username Storage**: GitHub username stored in `src/data/github_username.txt`
- **Confirmation Required**: Voice confirmation before any repository creation
- **Error Handling**: Graceful error handling for network issues and API failures

#### 🛠️ Technical Details

**Dependencies:**
- `requests`: GitHub API communication
- `pyttsx3`: Text-to-speech functionality
- `speech_recognition`: Voice command recognition
- `subprocess`: Git operations and VS Code integration
- `json`: API response parsing
- `pathlib`: File path handling

**API Endpoints Used:**
- `GET /repos/{owner}/{repo}`: Check repository existence
- `POST /user/repos`: Create new repository

**File Structure:**
```
src/features/
├── github_repo.py          # Main GitHub repository manager
├── test_github_repo.py     # Test suite for the feature
└── README.md              # This documentation
```

#### 🧪 Testing

Run the test suite to verify the feature works correctly:

```bash
# Run GitHub repository feature tests
python src/features/test_github_repo.py
```

**Test Coverage:**
- ✅ Module import testing
- ✅ Manager initialization
- ✅ Repository name extraction
- ✅ Dependency verification

#### 🚨 Troubleshooting

**Common Issues:**

1. **"GitHub token not configured"**
   - Ensure you've set up your GitHub Personal Access Token
   - Check that the token has "repo" permissions

2. **"VS Code not found"**
   - Install Visual Studio Code
   - Add VS Code to your system PATH
   - Or use VS Code Insiders

3. **"Failed to clone repository"**
   - Ensure Git is installed on your system
   - Check your internet connection
   - Verify the repository URL is correct

4. **"Repository creation failed"**
   - Check your GitHub token permissions
   - Ensure the repository name is valid
   - Verify your GitHub account has repository creation privileges

#### 🔄 Future Enhancements

- **Repository Templates**: Pre-configured repository templates
- **Branch Management**: Create and manage branches via voice
- **Issue Creation**: Create GitHub issues by voice command
- **Pull Request Management**: Handle pull requests via voice
- **Repository Settings**: Configure repository settings by voice
- **Multi-Account Support**: Support for multiple GitHub accounts

---

## 📝 Adding New Features

To add a new feature to JARVIS:

1. **Create Feature Module**: Add your feature file to `src/features/`
2. **Update Main Handler**: Add voice command handlers in `src/core/main.py`
3. **Add Tests**: Create test files for your feature
4. **Update Documentation**: Document your feature in this README
5. **Update Dependencies**: Add required packages to `src/utils/requirements.txt`

### Feature Template

```python
# src/features/your_feature.py

import pyttsx3
import speech_recognition

class YourFeatureManager:
    def __init__(self):
        # Initialize your feature
        pass
    
    def speak(self, audio):
        # Text-to-speech functionality
        pass
    
    def take_command(self):
        # Voice command recognition
        pass
    
    def your_main_function(self):
        # Main feature logic
        pass

def your_feature_function():
    """Main function to handle your feature"""
    manager = YourFeatureManager()
    # Your feature logic here

if __name__ == "__main__":
    your_feature_function()
```

### Main Handler Integration

```python
# In src/core/main.py

elif "your voice command" in query:
    try:
        from your_feature import your_feature_function
        your_feature_function()
    except ImportError as e:
        speak("Feature not available. Please check the installation.")
    except Exception as e:
        speak("An error occurred while using the feature.")
```

---

*JARVIS Features - Extending the capabilities of your personal AI assistant* 🤖