# Cross-Platform Compatibility Module for JARVIS A.I.
# This module enables JARVIS to run on Windows, macOS, and Linux

import os
import sys
import json
import platform
import subprocess
import logging
import shutil
from pathlib import Path
import importlib.util

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("cross_platform")

class CrossPlatformCompatibility:
    def __init__(self, config_path=None):
        """Initialize the cross-platform compatibility system"""
        # Detect current platform
        self.system = platform.system().lower()
        self.is_windows = self.system == "windows"
        self.is_macos = self.system == "darwin"
        self.is_linux = self.system == "linux"
        
        # Default configuration
        self.config = {
            "platform_specific_paths": {
                "windows": {
                    "app_data": os.path.join(os.environ.get("APPDATA", ""), "JARVIS-AI"),
                    "user_config": os.path.join(os.environ.get("USERPROFILE", ""), ".jarvis"),
                    "temp": os.path.join(os.environ.get("TEMP", ""), "JARVIS-AI")
                },
                "macos": {
                    "app_data": os.path.expanduser("~/Library/Application Support/JARVIS-AI"),
                    "user_config": os.path.expanduser("~/.jarvis"),
                    "temp": "/tmp/JARVIS-AI"
                },
                "linux": {
                    "app_data": os.path.expanduser("~/.local/share/JARVIS-AI"),
                    "user_config": os.path.expanduser("~/.config/jarvis"),
                    "temp": "/tmp/JARVIS-AI"
                }
            },
            "platform_specific_commands": {
                "windows": {
                    "open_file": "start",
                    "open_url": "start",
                    "play_audio": "powershell -c (New-Object Media.SoundPlayer '{}')",
                    "system_volume": "powershell -c \"$obj = New-Object -ComObject WScript.Shell; $obj.SendKeys([char]175)\""
                },
                "macos": {
                    "open_file": "open",
                    "open_url": "open",
                    "play_audio": "afplay",
                    "system_volume": "osascript -e 'set volume output volume {}'"
                },
                "linux": {
                    "open_file": "xdg-open",
                    "open_url": "xdg-open",
                    "play_audio": "paplay",
                    "system_volume": "amixer -D pulse sset Master {}%"
                }
            },
            "required_dependencies": {
                "windows": [
                    "pywin32",
                    "pyaudio",
                    "pyttsx3"
                ],
                "macos": [
                    "pyobjc",
                    "pyaudio",
                    "pyttsx3"
                ],
                "linux": [
                    "python3-dbus",
                    "python3-gi",
                    "python3-pyaudio",
                    "espeak"
                ]
            },
            "feature_compatibility": {
                "voice_recognition": {
                    "windows": True,
                    "macos": True,
                    "linux": True
                },
                "text_to_speech": {
                    "windows": True,
                    "macos": True,
                    "linux": True
                },
                "system_control": {
                    "windows": True,
                    "macos": True,
                    "linux": True
                },
                "gui": {
                    "windows": True,
                    "macos": True,
                    "linux": True
                },
                "hotword_detection": {
                    "windows": True,
                    "macos": True,
                    "linux": True
                }
            },
            "autostart_config": {
                "windows": {
                    "enabled": False,
                    "method": "registry",  # registry, startup_folder
                    "path": "HKEY_CURRENT_USER\\Software\\Microsoft\\Windows\\CurrentVersion\\Run"
                },
                "macos": {
                    "enabled": False,
                    "method": "launchd",  # launchd, login_items
                    "path": "~/Library/LaunchAgents/com.jarvis.ai.plist"
                },
                "linux": {
                    "enabled": False,
                    "method": "systemd",  # systemd, autostart_file
                    "path": "~/.config/autostart/jarvis.desktop"
                }
            },
            "fallback_options": {
                "speech_recognition": {
                    "windows": ["google", "sphinx", "azure"],
                    "macos": ["google", "sphinx", "azure"],
                    "linux": ["google", "sphinx", "azure"]
                },
                "text_to_speech": {
                    "windows": ["pyttsx3", "google", "azure"],
                    "macos": ["pyttsx3", "google", "azure"],
                    "linux": ["espeak", "pyttsx3", "google"]
                }
            }
        }
        
        # Load custom configuration if provided
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    custom_config = json.load(f)
                    if "cross_platform" in custom_config:
                        self.config.update(custom_config["cross_platform"])
                logger.info(f"Loaded cross-platform configuration from {config_path}")
            except Exception as e:
                logger.error(f"Error loading cross-platform config: {e}")
        
        # Create platform-specific directories
        self._create_platform_directories()
        
        # Check platform compatibility
        self.compatibility_issues = self._check_platform_compatibility()
        if self.compatibility_issues:
            logger.warning(f"Detected {len(self.compatibility_issues)} compatibility issues")
            for issue in self.compatibility_issues:
                logger.warning(f"Compatibility issue: {issue}")
    
    def _create_platform_directories(self):
        """Create platform-specific directories"""
        try:
            platform_paths = self.config["platform_specific_paths"].get(self.system, {})
            for path_name, path in platform_paths.items():
                if path and not os.path.exists(path):
                    os.makedirs(path, exist_ok=True)
                    logger.info(f"Created directory: {path}")
        except Exception as e:
            logger.error(f"Error creating platform directories: {e}")
    
    def _check_platform_compatibility(self):
        """Check for platform compatibility issues"""
        issues = []
        
        # Check if current platform is supported
        if not (self.is_windows or self.is_macos or self.is_linux):
            issues.append(f"Unsupported platform: {platform.system()}")
            return issues
        
        # Check required dependencies
        required_deps = self.config["required_dependencies"].get(self.system, [])
        for dep in required_deps:
            if not self._is_dependency_installed(dep):
                issues.append(f"Missing dependency: {dep}")
        
        # Check feature compatibility
        for feature, platforms in self.config["feature_compatibility"].items():
            if not platforms.get(self.system, False):
                issues.append(f"Feature not supported on {self.system}: {feature}")
        
        return issues
    
    def _is_dependency_installed(self, dependency):
        """Check if a dependency is installed"""
        # For Python packages
        if dependency.startswith("python") or dependency in ["pywin32", "pyaudio", "pyttsx3", "pyobjc"]:
            try:
                importlib.util.find_spec(dependency.replace("python3-", "").replace("python-", ""))
                return True
            except ImportError:
                return False
        
        # For system packages on Linux
        if self.is_linux:
            try:
                # Check if package is installed using dpkg (Debian/Ubuntu) or rpm (Fedora/RHEL)
                if shutil.which("dpkg"):
                    result = subprocess.run(["dpkg", "-s", dependency], 
                                          stdout=subprocess.PIPE, 
                                          stderr=subprocess.PIPE, 
                                          text=True)
                    return result.returncode == 0
                elif shutil.which("rpm"):
                    result = subprocess.run(["rpm", "-q", dependency], 
                                          stdout=subprocess.PIPE, 
                                          stderr=subprocess.PIPE, 
                                          text=True)
                    return result.returncode == 0
            except Exception:
                pass
        
        # For macOS, check if command exists
        if self.is_macos and dependency in ["afplay", "osascript"]:
            return shutil.which(dependency) is not None
        
        # For Windows, check if command exists
        if self.is_windows and dependency in ["powershell"]:
            return shutil.which(dependency) is not None
        
        # Default to assuming it's installed if we can't check
        return True
    
    def get_platform_path(self, path_type):
        """Get platform-specific path"""
        platform_paths = self.config["platform_specific_paths"].get(self.system, {})
        return platform_paths.get(path_type, "")
    
    def get_platform_command(self, command_type, *args):
        """Get platform-specific command"""
        platform_commands = self.config["platform_specific_commands"].get(self.system, {})
        command_template = platform_commands.get(command_type, "")
        
        if not command_template:
            logger.warning(f"Command type '{command_type}' not defined for {self.system}")
            return ""
        
        try:
            # Format command with arguments
            if args:
                return command_template.format(*args)
            return command_template
        except Exception as e:
            logger.error(f"Error formatting command: {e}")
            return ""
    
    def execute_platform_command(self, command_type, *args, **kwargs):
        """Execute a platform-specific command"""
        command = self.get_platform_command(command_type, *args)
        if not command:
            return False, "Command not available for this platform"
        
        try:
            # Get additional kwargs for subprocess.run
            timeout = kwargs.get("timeout", 30)
            shell = kwargs.get("shell", True)
            check = kwargs.get("check", False)
            
            # Execute command
            result = subprocess.run(
                command,
                shell=shell,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=timeout,
                check=check
            )
            
            success = result.returncode == 0
            output = result.stdout if success else result.stderr
            
            return success, output
        
        except subprocess.TimeoutExpired:
            return False, "Command timed out"
        
        except subprocess.SubprocessError as e:
            return False, f"Command execution error: {str(e)}"
        
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def open_file(self, file_path):
        """Open a file using the platform's default application"""
        return self.execute_platform_command("open_file", file_path)
    
    def open_url(self, url):
        """Open a URL in the platform's default browser"""
        return self.execute_platform_command("open_url", url)
    
    def play_audio(self, audio_file):
        """Play an audio file using platform-specific method"""
        return self.execute_platform_command("play_audio", audio_file)
    
    def set_system_volume(self, volume_level):
        """Set system volume (0-100)"""
        # Ensure volume is within valid range
        volume = max(0, min(100, volume_level))
        return self.execute_platform_command("system_volume", volume)
    
    def setup_autostart(self, enable=True):
        """Configure JARVIS to start automatically on system boot"""
        autostart_config = self.config["autostart_config"].get(self.system, {})
        method = autostart_config.get("method", "")
        path = autostart_config.get("path", "")
        
        if not method or not path:
            return False, f"Autostart not configured for {self.system}"
        
        try:
            if self.is_windows:
                return self._setup_windows_autostart(enable, method, path)
            
            elif self.is_macos:
                return self._setup_macos_autostart(enable, method, path)
            
            elif self.is_linux:
                return self._setup_linux_autostart(enable, method, path)
            
            else:
                return False, "Unsupported platform"
        
        except Exception as e:
            logger.error(f"Error setting up autostart: {e}")
            return False, f"Error: {str(e)}"
    
    def _setup_windows_autostart(self, enable, method, path):
        """Setup autostart on Windows"""
        import winreg
        
        jarvis_path = os.path.abspath(sys.argv[0])
        key_path = "Software\\Microsoft\\Windows\\CurrentVersion\\Run"
        
        try:
            if method == "registry":
                # Open registry key
                key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, 
                                     winreg.KEY_SET_VALUE | winreg.KEY_QUERY_VALUE)
                
                if enable:
                    # Add to registry
                    winreg.SetValueEx(key, "JARVIS-AI", 0, winreg.REG_SZ, f'"{jarvis_path}"')
                    logger.info("Added JARVIS to Windows startup registry")
                else:
                    # Remove from registry
                    try:
                        winreg.DeleteValue(key, "JARVIS-AI")
                        logger.info("Removed JARVIS from Windows startup registry")
                    except FileNotFoundError:
                        # Key doesn't exist, which is fine if we're disabling
                        pass
                
                winreg.CloseKey(key)
                return True, "Windows autostart configured successfully"
            
            elif method == "startup_folder":
                startup_folder = os.path.join(os.environ["APPDATA"], 
                                            "Microsoft\\Windows\\Start Menu\\Programs\\Startup")
                shortcut_path = os.path.join(startup_folder, "JARVIS-AI.lnk")
                
                if enable:
                    # Create shortcut in startup folder
                    import pythoncom
                    from win32com.client import Dispatch
                    
                    shell = Dispatch("WScript.Shell")
                    shortcut = shell.CreateShortCut(shortcut_path)
                    shortcut.Targetpath = jarvis_path
                    shortcut.WorkingDirectory = os.path.dirname(jarvis_path)
                    shortcut.IconLocation = os.path.join(os.path.dirname(jarvis_path), 
                                                      "media", "icons", "jarvis.ico")
                    shortcut.save()
                    logger.info(f"Created startup shortcut at {shortcut_path}")
                else:
                    # Remove shortcut from startup folder
                    if os.path.exists(shortcut_path):
                        os.remove(shortcut_path)
                        logger.info(f"Removed startup shortcut from {shortcut_path}")
                
                return True, "Windows autostart configured successfully"
            
            else:
                return False, f"Unsupported autostart method for Windows: {method}"
        
        except Exception as e:
            logger.error(f"Windows autostart error: {e}")
            return False, f"Error configuring Windows autostart: {str(e)}"
    
    def _setup_macos_autostart(self, enable, method, path):
        """Setup autostart on macOS"""
        jarvis_path = os.path.abspath(sys.argv[0])
        expanded_path = os.path.expanduser(path)
        
        try:
            if method == "launchd":
                # Create or remove launchd plist file
                if enable:
                    # Create plist content
                    plist_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.jarvis.ai</string>
    <key>ProgramArguments</key>
    <array>
        <string>python3</string>
        <string>{jarvis_path}</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <false/>
    <key>StandardErrorPath</key>
    <string>/tmp/jarvis.err</string>
    <key>StandardOutPath</key>
    <string>/tmp/jarvis.out</string>
</dict>
</plist>
"""
                    
                    # Create directory if it doesn't exist
                    os.makedirs(os.path.dirname(expanded_path), exist_ok=True)
                    
                    # Write plist file
                    with open(expanded_path, 'w') as f:
                        f.write(plist_content)
                    
                    # Load the plist
                    subprocess.run(["launchctl", "load", expanded_path], 
                                  stdout=subprocess.PIPE, 
                                  stderr=subprocess.PIPE)
                    
                    logger.info(f"Created and loaded launchd plist at {expanded_path}")
                else:
                    # Unload and remove plist file
                    if os.path.exists(expanded_path):
                        subprocess.run(["launchctl", "unload", expanded_path], 
                                      stdout=subprocess.PIPE, 
                                      stderr=subprocess.PIPE)
                        os.remove(expanded_path)
                        logger.info(f"Unloaded and removed launchd plist from {expanded_path}")
                
                return True, "macOS autostart configured successfully"
            
            elif method == "login_items":
                if enable:
                    # Add to login items using AppleScript
                    script = f"""tell application "System Events" to make login item at end with properties {{path:"{jarvis_path}", hidden:false}}"""
                    subprocess.run(["osascript", "-e", script], 
                                  stdout=subprocess.PIPE, 
                                  stderr=subprocess.PIPE)
                    logger.info("Added JARVIS to macOS login items")
                else:
                    # Remove from login items using AppleScript
                    script = f"""tell application "System Events" to delete login item "{os.path.basename(jarvis_path)}"""
                    subprocess.run(["osascript", "-e", script], 
                                  stdout=subprocess.PIPE, 
                                  stderr=subprocess.PIPE)
                    logger.info("Removed JARVIS from macOS login items")
                
                return True, "macOS autostart configured successfully"
            
            else:
                return False, f"Unsupported autostart method for macOS: {method}"
        
        except Exception as e:
            logger.error(f"macOS autostart error: {e}")
            return False, f"Error configuring macOS autostart: {str(e)}"
    
    def _setup_linux_autostart(self, enable, method, path):
        """Setup autostart on Linux"""
        jarvis_path = os.path.abspath(sys.argv[0])
        expanded_path = os.path.expanduser(path)
        
        try:
            if method == "systemd":
                # Create or remove systemd user service
                service_dir = os.path.expanduser("~/.config/systemd/user")
                service_path = os.path.join(service_dir, "jarvis.service")
                
                if enable:
                    # Create service content
                    service_content = f"""[Unit]
Description=JARVIS AI Assistant
After=network.target

[Service]
ExecStart=/usr/bin/python3 {jarvis_path}
Restart=on-failure
RestartSec=5

[Install]
WantedBy=default.target
"""
                    
                    # Create directory if it doesn't exist
                    os.makedirs(service_dir, exist_ok=True)
                    
                    # Write service file
                    with open(service_path, 'w') as f:
                        f.write(service_content)
                    
                    # Enable and start the service
                    subprocess.run(["systemctl", "--user", "enable", "jarvis.service"], 
                                  stdout=subprocess.PIPE, 
                                  stderr=subprocess.PIPE)
                    subprocess.run(["systemctl", "--user", "start", "jarvis.service"], 
                                  stdout=subprocess.PIPE, 
                                  stderr=subprocess.PIPE)
                    
                    logger.info(f"Created and enabled systemd user service at {service_path}")
                else:
                    # Disable and remove service file
                    if os.path.exists(service_path):
                        subprocess.run(["systemctl", "--user", "stop", "jarvis.service"], 
                                      stdout=subprocess.PIPE, 
                                      stderr=subprocess.PIPE)
                        subprocess.run(["systemctl", "--user", "disable", "jarvis.service"], 
                                      stdout=subprocess.PIPE, 
                                      stderr=subprocess.PIPE)
                        os.remove(service_path)
                        logger.info(f"Disabled and removed systemd user service from {service_path}")
                
                return True, "Linux systemd autostart configured successfully"
            
            elif method == "autostart_file":
                # Create or remove .desktop file in autostart directory
                autostart_dir = os.path.expanduser("~/.config/autostart")
                desktop_path = os.path.join(autostart_dir, "jarvis.desktop")
                
                if enable:
                    # Create desktop file content
                    desktop_content = f"""[Desktop Entry]
Type=Application
Name=JARVIS AI
Exec=python3 {jarvis_path}
Icon={os.path.join(os.path.dirname(jarvis_path), "media", "icons", "jarvis.png")}
Comment=JARVIS AI Assistant
Terminal=false
Categories=Utility;
StartupNotify=true
X-GNOME-Autostart-enabled=true
"""
                    
                    # Create directory if it doesn't exist
                    os.makedirs(autostart_dir, exist_ok=True)
                    
                    # Write desktop file
                    with open(desktop_path, 'w') as f:
                        f.write(desktop_content)
                    
                    # Make it executable
                    os.chmod(desktop_path, 0o755)
                    
                    logger.info(f"Created autostart desktop file at {desktop_path}")
                else:
                    # Remove desktop file
                    if os.path.exists(desktop_path):
                        os.remove(desktop_path)
                        logger.info(f"Removed autostart desktop file from {desktop_path}")
                
                return True, "Linux autostart file configured successfully"
            
            else:
                return False, f"Unsupported autostart method for Linux: {method}"
        
        except Exception as e:
            logger.error(f"Linux autostart error: {e}")
            return False, f"Error configuring Linux autostart: {str(e)}"
    
    def install_dependencies(self):
        """Install platform-specific dependencies"""
        required_deps = self.config["required_dependencies"].get(self.system, [])
        
        if not required_deps:
            return True, "No dependencies to install"
        
        try:
            if self.is_windows or self.is_macos:
                # Install Python packages using pip
                python_deps = [dep for dep in required_deps 
                              if not dep.startswith("python") and not self._is_dependency_installed(dep)]
                
                if python_deps:
                    cmd = [sys.executable, "-m", "pip", "install"] + python_deps
                    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                    
                    if result.returncode != 0:
                        return False, f"Failed to install dependencies: {result.stderr}"
                    
                    logger.info(f"Installed Python dependencies: {', '.join(python_deps)}")
            
            elif self.is_linux:
                # Check for apt or yum/dnf
                apt_available = shutil.which("apt") is not None
                dnf_available = shutil.which("dnf") is not None or shutil.which("yum") is not None
                
                if apt_available:
                    # Install system packages using apt
                    system_deps = [dep for dep in required_deps 
                                 if dep.startswith("python") and not self._is_dependency_installed(dep)]
                    
                    if system_deps:
                        cmd = ["sudo", "apt", "install", "-y"] + system_deps
                        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                        
                        if result.returncode != 0:
                            return False, f"Failed to install dependencies: {result.stderr}"
                        
                        logger.info(f"Installed system dependencies: {', '.join(system_deps)}")
                
                elif dnf_available:
                    # Install system packages using dnf/yum
                    system_deps = [dep for dep in required_deps 
                                 if dep.startswith("python") and not self._is_dependency_installed(dep)]
                    
                    if system_deps:
                        dnf_cmd = "dnf" if shutil.which("dnf") else "yum"
                        cmd = ["sudo", dnf_cmd, "install", "-y"] + system_deps
                        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                        
                        if result.returncode != 0:
                            return False, f"Failed to install dependencies: {result.stderr}"
                        
                        logger.info(f"Installed system dependencies: {', '.join(system_deps)}")
                
                # Install Python packages using pip
                python_deps = [dep.replace("python3-", "").replace("python-", "") 
                              for dep in required_deps 
                              if not dep.startswith("python") and not self._is_dependency_installed(dep)]
                
                if python_deps:
                    cmd = [sys.executable, "-m", "pip", "install"] + python_deps
                    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                    
                    if result.returncode != 0:
                        return False, f"Failed to install Python dependencies: {result.stderr}"
                    
                    logger.info(f"Installed Python dependencies: {', '.join(python_deps)}")
            
            return True, "Dependencies installed successfully"
        
        except Exception as e:
            logger.error(f"Error installing dependencies: {e}")
            return False, f"Error: {str(e)}"
    
    def get_platform_info(self):
        """Get detailed information about the current platform"""
        info = {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "architecture": platform.machine(),
            "processor": platform.processor(),
            "python_version": platform.python_version(),
            "python_implementation": platform.python_implementation(),
            "is_64bit": sys.maxsize > 2**32,
            "platform_paths": self.config["platform_specific_paths"].get(self.system, {}),
            "compatibility_issues": self.compatibility_issues
        }
        
        # Add platform-specific information
        if self.is_windows:
            try:
                import winreg
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, 
                                    "SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion")
                info["windows_edition"] = winreg.QueryValueEx(key, "ProductName")[0]
                info["windows_build"] = winreg.QueryValueEx(key, "CurrentBuild")[0]
                winreg.CloseKey(key)
            except:
                pass
        
        elif self.is_macos:
            try:
                result = subprocess.run(["sw_vers"], 
                                      stdout=subprocess.PIPE, 
                                      stderr=subprocess.PIPE, 
                                      text=True)
                if result.returncode == 0:
                    for line in result.stdout.splitlines():
                        if "ProductVersion" in line:
                            info["macos_version"] = line.split(":")[1].strip()
                        elif "BuildVersion" in line:
                            info["macos_build"] = line.split(":")[1].strip()
            except:
                pass
        
        elif self.is_linux:
            try:
                # Get distribution information
                if os.path.exists("/etc/os-release"):
                    with open("/etc/os-release", "r") as f:
                        for line in f:
                            if line.startswith("NAME="):
                                info["linux_distro"] = line.split("=")[1].strip().strip('"')
                            elif line.startswith("VERSION="):
                                info["linux_version"] = line.split("=")[1].strip().strip('"')
            except:
                pass
        
        return info
    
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
            
            # Update cross-platform section
            full_config["cross_platform"] = self.config
            
            # Save updated config
            with open(config_path, 'w') as f:
                json.dump(full_config, f, indent=4)
                
            logger.info(f"Cross-platform configuration saved to {config_path}")
            return True
        except Exception as e:
            logger.error(f"Error saving cross-platform config: {e}")
            return False

# Example usage
if __name__ == "__main__":
    # Create instance with default settings
    platform_handler = CrossPlatformCompatibility()
    
    # Print platform information
    platform_info = platform_handler.get_platform_info()
    print(f"Running on {platform_info['system']} {platform_info.get('release', '')}")
    
    # Example: Open a URL
    # success, message = platform_handler.open_url("https://www.example.com")
    # print(message)
    
    # Example: Play an audio file
    # audio_file = os.path.join("media", "sounds", "notification.wav")
    # platform_handler.play_audio(audio_file)
    
    # Example: Set system volume
    # platform_handler.set_system_volume(50)