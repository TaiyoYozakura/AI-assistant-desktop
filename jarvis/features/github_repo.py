import os
import subprocess
import requests
import json
import webbrowser
from pathlib import Path
import pyttsx3
import speech_recognition
import sys

# Add utils directory to path for importing config manager
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'utils'))
from config_manager import config

class GitHubRepoManager:
    def __init__(self):
        self.engine = pyttsx3.init("sapi5")
        voices = self.engine.getProperty("voices")
        self.engine.setProperty("voice", voices[0].id)
        self.engine.setProperty("rate", config.get_speech_rate())
        
        # GitHub API configuration
        self.github_token = config.get_github_token()
        self.github_username = config.get_github_username()
        self.api_base_url = config.get('github.api_base_url', "https://api.github.com")
        
    def speak(self, audio):
        """Convert text to speech"""
        self.engine.say(audio)
        self.engine.runAndWait()
        
    def take_command(self):
        """Take voice command from user"""
        r = speech_recognition.Recognizer()
        with speech_recognition.Microphone() as source:
            print("Listening.....")
            r.pause_threshold = 1
            r.energy_threshold = 300
            audio = r.listen(source, 0, 4)

        try:
            print("Understanding..")
            query = r.recognize_google(audio, language='en-in')
            print(f"You Said: {query}\n")
            return query.lower()
        except Exception as e:
            print("Say that again")
            return "None"
    
    def get_github_token(self):
        """Get GitHub token from config or prompt user"""
        token = config.get_github_token()
        if token and token != "YOUR_GITHUB_TOKEN_HERE":
            return token
        else:
            print("GitHub token not configured. Please update config.json with your token.")
            print("1. Go to GitHub.com → Settings → Developer settings → Personal access tokens")
            print("2. Generate new token with 'repo' permissions")
            token = input("Enter your GitHub Personal Access Token: ")
            
            # Update config
            config.set('github.token', token)
            config.save_config()
            return token
    
    def get_github_username(self):
        """Get GitHub username from config or prompt user"""
        username = config.get_github_username()
        if username and username != "YOUR_GITHUB_USERNAME_HERE":
            return username
        else:
            username = input("Enter your GitHub username: ")
            
            # Update config
            config.set('github.username', username)
            config.save_config()
            return username
    
    def check_repo_exists(self, repo_name):
        """Check if repository already exists on GitHub"""
        if not self.github_token or not self.github_username:
            return False
            
        headers = {
            "Authorization": f"token {self.github_token}",
            "Accept": "application/vnd.github.v3+json"
        }
        
        url = f"{self.api_base_url}/repos/{self.github_username}/{repo_name}"
        response = requests.get(url, headers=headers)
        
        return response.status_code == 200
    
    def create_github_repo(self, repo_name, description="", is_private=False):
        """Create a new GitHub repository"""
        if not self.github_token:
            self.speak("GitHub token not configured. Please set up your GitHub token first.")
            return False
            
        headers = {
            "Authorization": f"token {self.github_token}",
            "Accept": "application/vnd.github.v3+json"
        }
        
        data = {
            "name": repo_name,
            "description": description,
            "private": is_private,
            "auto_init": True  # Initialize with README
        }
        
        url = f"{self.api_base_url}/user/repos"
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code == 201:
            return True
        else:
            print(f"Error creating repository: {response.text}")
            return False
    
    def clone_repo(self, repo_name, local_path=None):
        """Clone repository to local machine"""
        if not local_path:
            # Default to Documents folder
            documents_path = os.path.expanduser("~/Documents")
            local_path = os.path.join(documents_path, repo_name)
        
        repo_url = f"https://github.com/{self.github_username}/{repo_name}.git"
        
        try:
            # Clone the repository
            subprocess.run(["git", "clone", repo_url, local_path], check=True)
            return local_path
        except subprocess.CalledProcessError as e:
            print(f"Error cloning repository: {e}")
            return None
    
    def open_in_vscode(self, folder_path):
        """Open folder in VS Code"""
        try:
            subprocess.run(["code", folder_path], check=True)
            return True
        except subprocess.CalledProcessError:
            # Try alternative methods
            try:
                subprocess.run(["code-insiders", folder_path], check=True)
                return True
            except subprocess.CalledProcessError:
                print("VS Code not found. Please install VS Code or add it to PATH.")
                return False
    
    def create_repo_with_confirmation(self, repo_name):
        """Create GitHub repository with voice confirmation"""
        self.speak(f"Checking if repository {repo_name} already exists")
        
        # Check if repo already exists
        if self.check_repo_exists(repo_name):
            self.speak(f"Repository {repo_name} already exists. Opening it in VS Code.")
            
            # Try to clone if not already cloned
            local_path = os.path.join(os.path.expanduser("~/Documents"), repo_name)
            if not os.path.exists(local_path):
                self.speak("Cloning repository to local machine")
                local_path = self.clone_repo(repo_name)
                if not local_path:
                    self.speak("Failed to clone repository")
                    return False
            
            # Open in VS Code
            if self.open_in_vscode(local_path):
                self.speak(f"Opened {repo_name} in VS Code")
            else:
                self.speak("Failed to open VS Code")
            return True
        
        # Repository doesn't exist, ask for confirmation
        self.speak(f"Do you want to create a new GitHub repository named {repo_name}? Say confirm or reject")
        
        confirmation = self.take_command()
        
        if "confirm" in confirmation or "create" in confirmation or "sure" in confirmation:
            self.speak("Should the repository be private? Say confirm for private, reject for public")
            privacy_choice = self.take_command()
            
            if "confirm" in privacy_choice or "private" in privacy_choice:
                is_private = True
            elif "reject" in privacy_choice or "public" in privacy_choice:
                is_private = False
            else:
                self.speak("I didn't understand. Setting repository as public by default")
                is_private = False
            
            self.speak(f"Creating {repo_name} as {'private' if is_private else 'public'} repository")
            
            # Create the repository
            if self.create_github_repo(repo_name, is_private=is_private):
                self.speak(f"Repository {repo_name} created successfully")
                
                # Clone to local machine
                self.speak("Cloning repository to local machine")
                local_path = self.clone_repo(repo_name)
                
                if local_path:
                    # Open in VS Code
                    if self.open_in_vscode(local_path):
                        self.speak(f"Repository {repo_name} opened in VS Code")
                    else:
                        self.speak("Repository created but failed to open VS Code")
                else:
                    self.speak("Repository created but failed to clone locally")
                
                return True
            else:
                self.speak("Failed to create repository. Please check your GitHub token and try again")
                return False
        elif "reject" in confirmation or "no" in confirmation or "cancel" in confirmation:
            self.speak("Repository creation cancelled")
            return False
        else:
            self.speak("I didn't understand your response. Repository creation cancelled")
            return False
    
    def extract_repo_name(self, query):
        """Extract repository name from voice command"""
        # Remove common words from the query
        words_to_remove = [
            "create", "github", "repository", "repo", "new", "make", "build",
            "jarvis", "please", "can", "you", "a", "an", "the"
        ]
        
        query_words = query.split()
        repo_name_words = [word for word in query_words if word.lower() not in words_to_remove]
        
        if repo_name_words:
            repo_name = "_".join(repo_name_words)
            # Clean up the name (remove special characters, keep alphanumeric and hyphens)
            import re
            repo_name = re.sub(r'[^a-zA-Z0-9_-]', '', repo_name)
            return repo_name
        else:
            return None

def create_github_repository():
    """Main function to handle GitHub repository creation"""
    manager = GitHubRepoManager()
    
    manager.speak("What would you like to name your GitHub repository?")
    repo_name_query = manager.take_command()
    
    if repo_name_query == "None":
        manager.speak("I didn't understand the repository name. Please try again.")
        return
    
    repo_name = manager.extract_repo_name(repo_name_query)
    
    if not repo_name:
        manager.speak("Please provide a valid repository name")
        return
    
    manager.speak(f"Repository name extracted: {repo_name}")
    manager.create_repo_with_confirmation(repo_name)

if __name__ == "__main__":
    create_github_repository() 