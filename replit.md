# Jarvis AI Assistant - Iron Man Inspired Voice Assistant

## Overview

This is a bilingual (Hindi/English) AI assistant inspired by Iron Man's J.A.R.V.I.S. The application features a sophisticated GUI with Iron Man-themed colors, voice recognition, text-to-speech capabilities, and OpenAI integration for intelligent responses. The system is designed to provide a cinematic user experience with animated visual effects and comprehensive system automation features.

## System Architecture

The application follows a modular architecture with clear separation of concerns:

### Core Components
- **Main Application (`main.py`)**: Entry point and application orchestrator
- **Jarvis AI Core (`jarvis_ai.py`)**: Central AI logic and component coordination
- **GUI Components (`gui_components.py`)**: Iron Man-themed user interface with animations
- **Voice Processor (`voice_processor.py`)**: Speech recognition and text-to-speech handling
- **OpenAI Handler (`openai_handler.py`)**: AI conversation management and API integration
- **System Automation (`system_automation.py`)**: Cross-platform system commands and app launching
- **Configuration (`config.py`)**: Centralized application settings

### Design Patterns
- **Observer Pattern**: GUI callbacks for real-time status updates
- **Queue-based Communication**: Thread-safe communication between components
- **Modular Architecture**: Each component handles specific functionality independently

## Key Components

### Voice Processing System
- **Speech Recognition**: Uses `speech_recognition` library for voice input
- **Text-to-Speech**: Implements `pyttsx3` for voice output with male voice preference
- **Language Detection**: Supports both Hindi and English with automatic detection
- **Wake Word Detection**: Responds to multiple wake words in both languages

### AI Integration
- **OpenAI API**: GPT-based conversational AI with context retention  
- **Bilingual Support**: System and user prompts for both English and Hindi
- **Conversation History**: Maintains context across interactions
- **Fallback Handling**: Graceful degradation when API key is unavailable

### System Automation
- **Cross-Platform Support**: Windows, macOS, and Linux compatibility
- **Application Launching**: Supports various applications (VS Code, Chrome, etc.)
- **Web Integration**: Direct web service access (Gmail, YouTube, etc.)
- **System Commands**: File operations and system control

### GUI System
- **Iron Man Theme**: Dark background with blue accent colors (#00BFFF, #1E90FF)
- **Animated Interface**: Pulse animations and listening indicators
- **Responsive Design**: Scalable 1200x800 window with proper styling
- **Real-time Updates**: Live status and response display

## Data Flow

1. **Voice Input**: Microphone captures audio → Speech recognition processes → Text extraction
2. **Wake Word Detection**: Continuous listening for activation phrases
3. **Command Processing**: Text analysis → Language detection → Intent classification
4. **AI Response**: OpenAI API call → Response generation → TTS conversion
5. **System Actions**: Command execution → Status feedback → GUI updates
6. **Output**: Audio response + Visual feedback through GUI

## External Dependencies

### Required APIs
- **OpenAI API**: For intelligent conversation and response generation
- **Weather API**: For weather-related queries (configured but not implemented)

### Python Libraries
- **GUI**: `tkinter` for interface, custom styling and animations
- **Voice**: `speech_recognition`, `pyttsx3` for audio processing
- **AI**: `openai` client library for API communication
- **System**: `platform`, `subprocess`, `webbrowser` for system integration
- **Utilities**: `langdetect`, `threading`, `queue` for supporting functionality

### System Requirements
- **Audio**: Microphone and speakers/headphones
- **Platform**: Cross-platform support (Windows, macOS, Linux)
- **Python**: Version 3.11+ with specified dependencies

## Deployment Strategy

### Replit Configuration
- **Runtime**: Python 3.11 with Nix package management
- **System Packages**: `espeak-ng` for TTS, `portaudio` for audio processing
- **Workflow**: Single-command execution via `python main.py`

### Environment Setup
- **API Keys**: OpenAI and Weather API keys via environment variables
- **Audio System**: Automatic microphone calibration and voice setup
- **GUI Initialization**: Automatic window centering and styling application

### Error Handling
- **Graceful Degradation**: Continues operation without API keys (limited functionality)
- **Audio Fallback**: Text-only mode if audio system unavailable
- **Cross-platform Compatibility**: Automatic OS detection and adaptation

## User Preferences

Preferred communication style: Simple, everyday language.
Target deployment: Local system with full audio hardware support (microphone and speakers)
Voice commands: Primary interaction method with text input as secondary option
Audio requirements: Full voice recognition and text-to-speech capabilities

## Changelog

Changelog:
- June 26, 2025. Initial setup
- June 26, 2025. Enhanced Iron Man interface with animated Stark Industries background image
- June 26, 2025. Fixed system automation for app launching, folder opening, and web search functionality
- June 26, 2025. Added comprehensive local deployment guide for full audio hardware support
- June 26, 2025. Integrated multi-ring orbital animations with arc reactor visualization
- June 26, 2025. Optimized for local system deployment with proper audio hardware integration