# Voice Biometrics Authentication Module for JARVIS A.I.
# This module enables user authentication through voice recognition

import os
import json
import numpy as np
import librosa
import sounddevice as sd
import soundfile as sf
import pickle
import time
from datetime import datetime
import hashlib
import threading
from sklearn.mixture import GaussianMixture
from pathlib import Path

class VoiceBiometrics:
    def __init__(self, config_path=None):
        """Initialize the voice biometrics system"""
        # Default configuration
        self.config = {
            "enrollment_samples": 3,           # Number of voice samples needed for enrollment
            "verification_threshold": 0.7,     # Threshold for voice verification (0-1)
            "sample_duration": 5,             # Duration of each voice sample in seconds
            "sample_rate": 16000,             # Audio sample rate
            "models_directory": "voice_models", # Directory to store voice models
            "feature_type": "mfcc",           # Feature extraction type (mfcc, mel)
            "n_mfcc": 20,                     # Number of MFCC features
            "gmm_components": 16,             # Number of Gaussian components for GMM
            "security_level": "medium",       # Security level (low, medium, high)
            "fallback_auth": True,            # Allow fallback to password if voice auth fails
            "enrolled_users": []              # List of enrolled users
        }
        
        # Security level settings
        self.security_levels = {
            "low": {
                "verification_threshold": 0.6,
                "required_samples": 1
            },
            "medium": {
                "verification_threshold": 0.7,
                "required_samples": 2
            },
            "high": {
                "verification_threshold": 0.8,
                "required_samples": 3
            }
        }
        
        # Load custom configuration if provided
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    custom_config = json.load(f)
                    if "voice_biometrics" in custom_config:
                        self.config.update(custom_config["voice_biometrics"])
            except Exception as e:
                print(f"Error loading voice biometrics config: {e}")
        
        # Apply security level settings
        if self.config["security_level"] in self.security_levels:
            level = self.security_levels[self.config["security_level"]]
            self.config["verification_threshold"] = level["verification_threshold"]
            self.required_samples = level["required_samples"]
        else:
            self.required_samples = 2  # Default
        
        # Create models directory if it doesn't exist
        self.models_dir = Path(self.config["models_directory"])
        os.makedirs(self.models_dir, exist_ok=True)
        
        # Initialize state variables
        self.is_recording = False
        self.current_audio = []
        self.user_models = {}
        
        # Load existing models
        self._load_models()
    
    def _load_models(self):
        """Load existing voice models"""
        try:
            for model_file in self.models_dir.glob("*.model"):
                username = model_file.stem
                with open(model_file, 'rb') as f:
                    self.user_models[username] = pickle.load(f)
                if username not in self.config["enrolled_users"]:
                    self.config["enrolled_users"].append(username)
            
            print(f"Loaded {len(self.user_models)} voice models")
        except Exception as e:
            print(f"Error loading voice models: {e}")
    
    def _save_model(self, username, model):
        """Save a voice model to disk"""
        try:
            model_path = self.models_dir / f"{username}.model"
            with open(model_path, 'wb') as f:
                pickle.dump(model, f)
            
            if username not in self.config["enrolled_users"]:
                self.config["enrolled_users"].append(username)
            
            return True
        except Exception as e:
            print(f"Error saving voice model: {e}")
            return False
    
    def _record_audio(self, duration=None):
        """Record audio from microphone"""
        if duration is None:
            duration = self.config["sample_duration"]
        
        sample_rate = self.config["sample_rate"]
        
        print(f"Recording for {duration} seconds...")
        self.is_recording = True
        self.current_audio = []
        
        # Record audio
        audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1)
        sd.wait()  # Wait until recording is finished
        self.is_recording = False
        
        # Convert to mono and normalize
        audio = audio.flatten()
        
        return audio, sample_rate
    
    def _extract_features(self, audio, sample_rate):
        """Extract features from audio signal"""
        try:
            if self.config["feature_type"] == "mfcc":
                # Extract MFCC features
                mfccs = librosa.feature.mfcc(
                    y=audio, 
                    sr=sample_rate, 
                    n_mfcc=self.config["n_mfcc"]
                )
                return mfccs.T  # Transpose to get time as first dimension
            
            elif self.config["feature_type"] == "mel":
                # Extract Mel spectrogram features
                mel_spec = librosa.feature.melspectrogram(
                    y=audio, 
                    sr=sample_rate
                )
                log_mel = librosa.power_to_db(mel_spec)
                return log_mel.T  # Transpose to get time as first dimension
            
            else:
                # Default to MFCC if unknown feature type
                mfccs = librosa.feature.mfcc(
                    y=audio, 
                    sr=sample_rate, 
                    n_mfcc=self.config["n_mfcc"]
                )
                return mfccs.T
        
        except Exception as e:
            print(f"Error extracting features: {e}")
            return None
    
    def _train_model(self, features):
        """Train a GMM model on the extracted features"""
        try:
            # Create and train GMM model
            gmm = GaussianMixture(
                n_components=self.config["gmm_components"],
                covariance_type='diag',
                max_iter=200,
                random_state=42
            )
            gmm.fit(features)
            return gmm
        
        except Exception as e:
            print(f"Error training model: {e}")
            return None
    
    def _score_verification(self, features, model):
        """Score verification attempt against a model"""
        try:
            # Calculate log likelihood score
            scores = model.score_samples(features)
            avg_score = np.mean(scores)
            
            # Normalize score to 0-1 range (higher is better match)
            # This is a simplified approach - in production, you'd use proper score normalization
            normalized_score = 1.0 / (1.0 + np.exp(-avg_score))
            
            return normalized_score
        
        except Exception as e:
            print(f"Error scoring verification: {e}")
            return 0.0
    
    def enroll_user(self, username):
        """Enroll a new user with voice samples"""
        if username in self.user_models:
            return False, f"User {username} is already enrolled"
        
        print(f"Enrolling user: {username}")
        print(f"We need {self.config['enrollment_samples']} voice samples")
        
        all_features = []
        
        # Collect multiple voice samples
        for i in range(self.config["enrollment_samples"]):
            print(f"\nSample {i+1}/{self.config['enrollment_samples']}")
            input("Press Enter to start recording...")
            
            # Record audio
            audio, sample_rate = self._record_audio()
            
            # Extract features
            features = self._extract_features(audio, sample_rate)
            if features is None:
                return False, "Failed to extract features from audio"
            
            all_features.append(features)
            
            # Wait between samples
            if i < self.config["enrollment_samples"] - 1:
                time.sleep(1)
        
        # Combine all features
        combined_features = np.vstack(all_features)
        
        # Train model
        model = self._train_model(combined_features)
        if model is None:
            return False, "Failed to train voice model"
        
        # Save model
        if self._save_model(username, model):
            self.user_models[username] = model
            return True, f"User {username} enrolled successfully"
        else:
            return False, "Failed to save voice model"
    
    def verify_user(self, username):
        """Verify a user's identity using voice"""
        if username not in self.user_models:
            return False, f"User {username} is not enrolled"
        
        print(f"Verifying user: {username}")
        print("Please speak for verification")
        input("Press Enter to start recording...")
        
        # Record audio
        audio, sample_rate = self._record_audio()
        
        # Extract features
        features = self._extract_features(audio, sample_rate)
        if features is None:
            return False, "Failed to extract features from audio"
        
        # Get user model
        model = self.user_models[username]
        
        # Score verification
        score = self._score_verification(features, model)
        threshold = self.config["verification_threshold"]
        
        print(f"Verification score: {score:.4f} (threshold: {threshold:.4f})")
        
        if score >= threshold:
            return True, f"User {username} verified successfully"
        else:
            return False, f"Verification failed for user {username}"
    
    def authenticate(self, username=None):
        """Authenticate a user with multiple verification attempts"""
        if not self.config["enrolled_users"]:
            return False, "No users enrolled in the system"
        
        # If username not provided, try to identify from enrolled users
        if username is None:
            if len(self.config["enrolled_users"]) == 1:
                username = self.config["enrolled_users"][0]
                print(f"Only one user enrolled: {username}")
            else:
                print("Multiple users enrolled. Please specify username.")
                return False, "Username required for authentication"
        
        if username not in self.user_models:
            return False, f"User {username} is not enrolled"
        
        print(f"Authenticating user: {username}")
        print(f"Security level: {self.config['security_level']}")
        print(f"Required successful verifications: {self.required_samples}")
        
        successful_verifications = 0
        max_attempts = self.required_samples + 2  # Allow some extra attempts
        
        for attempt in range(max_attempts):
            print(f"\nVerification attempt {attempt+1}/{max_attempts}")
            success, message = self.verify_user(username)
            
            if success:
                successful_verifications += 1
                print(f"Successful verifications: {successful_verifications}/{self.required_samples}")
                
                if successful_verifications >= self.required_samples:
                    # Log successful authentication
                    self._log_auth_event(username, True)
                    return True, f"User {username} authenticated successfully"
            
            # If we've used all attempts and still don't have enough successful verifications
            remaining_attempts = max_attempts - (attempt + 1)
            required_successes = self.required_samples - successful_verifications
            
            if required_successes > remaining_attempts:
                break
            
            if not success and attempt < max_attempts - 1:
                print("Verification failed. Please try again.")
                time.sleep(1)
        
        # Log failed authentication
        self._log_auth_event(username, False)
        
        # Check if fallback authentication is allowed
        if self.config["fallback_auth"]:
            print("Voice authentication failed. Fallback to password authentication.")
            return False, "Voice authentication failed. Use password instead."
        else:
            return False, "Authentication failed. Access denied."
    
    def remove_user(self, username):
        """Remove a user from the system"""
        if username not in self.user_models:
            return False, f"User {username} is not enrolled"
        
        try:
            # Remove model from memory
            del self.user_models[username]
            
            # Remove model file
            model_path = self.models_dir / f"{username}.model"
            if model_path.exists():
                os.remove(model_path)
            
            # Remove from enrolled users list
            if username in self.config["enrolled_users"]:
                self.config["enrolled_users"].remove(username)
            
            return True, f"User {username} removed successfully"
        
        except Exception as e:
            print(f"Error removing user: {e}")
            return False, f"Failed to remove user: {str(e)}"
    
    def update_user(self, username):
        """Update an existing user's voice model"""
        if username not in self.user_models:
            return False, f"User {username} is not enrolled"
        
        # Remove existing model
        success, message = self.remove_user(username)
        if not success:
            return False, f"Failed to update user: {message}"
        
        # Enroll user again
        return self.enroll_user(username)
    
    def _log_auth_event(self, username, success):
        """Log authentication events"""
        try:
            log_dir = Path("logs")
            os.makedirs(log_dir, exist_ok=True)
            
            log_file = log_dir / "auth_log.txt"
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            result = "SUCCESS" if success else "FAILURE"
            
            with open(log_file, 'a') as f:
                f.write(f"{timestamp} | {username} | {result}\n")
        
        except Exception as e:
            print(f"Error logging authentication event: {e}")
    
    def save_config(self, config_path):
        """Save current configuration to file"""
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(config_path), exist_ok=True)
            
            # Load existing config if it exists
            full_config = {}
            if os.path.exists(config_path):
                with open(config_path, 'r') as f:
                    full_config = json.load(f)
            
            # Update voice biometrics section
            full_config["voice_biometrics"] = self.config
            
            # Save updated config
            with open(config_path, 'w') as f:
                json.dump(full_config, f, indent=4)
                
            print(f"Voice biometrics configuration saved to {config_path}")
            return True
        except Exception as e:
            print(f"Error saving voice biometrics config: {e}")
            return False

# Example usage
if __name__ == "__main__":
    # Create instance with default settings
    voice_auth = VoiceBiometrics()
    
    # Example: Enroll a new user
    # success, message = voice_auth.enroll_user("test_user")
    # print(message)
    
    # Example: Verify a user
    # success, message = voice_auth.verify_user("test_user")
    # print(message)
    
    # Example: Authenticate a user
    # success, message = voice_auth.authenticate("test_user")
    # print(message)