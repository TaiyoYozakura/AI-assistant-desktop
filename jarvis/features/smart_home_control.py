# Smart Home Device Control Module for JARVIS A.I.
# This module enables control of various smart home devices through voice commands

import os
import json
import time
import requests
import threading
import socket
import logging
from datetime import datetime
from enum import Enum

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("smart_home")

class DeviceType(Enum):
    """Enum for supported device types"""
    LIGHT = "light"
    THERMOSTAT = "thermostat"
    SWITCH = "switch"
    PLUG = "plug"
    LOCK = "lock"
    CAMERA = "camera"
    SPEAKER = "speaker"
    FAN = "fan"
    BLIND = "blind"
    SENSOR = "sensor"

class PlatformType(Enum):
    """Enum for supported smart home platforms"""
    PHILIPS_HUE = "philips_hue"
    LIFX = "lifx"
    TP_LINK = "tp_link"
    NEST = "nest"
    ECOBEE = "ecobee"
    SMARTTHINGS = "smartthings"
    WEMO = "wemo"
    TUYA = "tuya"
    HOMEKIT = "homekit"
    GENERIC = "generic"

class SmartHomeControl:
    def __init__(self, config_path=None):
        """Initialize the smart home control system"""
        # Default configuration
        self.config = {
            "platforms": {},
            "devices": {},
            "rooms": {},
            "scenes": {},
            "discovery_enabled": True,
            "auto_connect": True,
            "default_platform": None,
            "polling_interval": 60,  # seconds
            "command_timeout": 10,   # seconds
            "debug_mode": False
        }
        
        # Platform-specific API handlers
        self.platform_handlers = {
            PlatformType.PHILIPS_HUE.value: self._handle_philips_hue,
            PlatformType.LIFX.value: self._handle_lifx,
            PlatformType.TP_LINK.value: self._handle_tp_link,
            PlatformType.NEST.value: self._handle_nest,
            PlatformType.ECOBEE.value: self._handle_ecobee,
            PlatformType.SMARTTHINGS.value: self._handle_smartthings,
            PlatformType.WEMO.value: self._handle_wemo,
            PlatformType.TUYA.value: self._handle_tuya,
            PlatformType.HOMEKIT.value: self._handle_homekit,
            PlatformType.GENERIC.value: self._handle_generic
        }
        
        # Device state cache
        self.device_states = {}
        
        # Active connections to platforms
        self.active_connections = {}
        
        # Background polling thread
        self.polling_thread = None
        self.polling_active = False
        
        # Load custom configuration if provided
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    custom_config = json.load(f)
                    if "smart_home" in custom_config:
                        self.config.update(custom_config["smart_home"])
                logger.info(f"Loaded smart home configuration from {config_path}")
            except Exception as e:
                logger.error(f"Error loading smart home config: {e}")
        
        # Initialize platform connections if auto-connect is enabled
        if self.config["auto_connect"]:
            self.connect_platforms()
        
        # Start polling thread if devices are configured
        if self.config["devices"] and self.config["polling_interval"] > 0:
            self.start_polling()
    
    def connect_platforms(self):
        """Connect to all configured smart home platforms"""
        for platform_id, platform_config in self.config["platforms"].items():
            platform_type = platform_config.get("type")
            if platform_type in self.platform_handlers:
                try:
                    logger.info(f"Connecting to platform: {platform_id} ({platform_type})")
                    handler = self.platform_handlers[platform_type]
                    success = handler("connect", platform_config)
                    
                    if success:
                        self.active_connections[platform_id] = {
                            "type": platform_type,
                            "connected": True,
                            "last_connected": datetime.now().isoformat()
                        }
                        logger.info(f"Successfully connected to {platform_id}")
                    else:
                        logger.warning(f"Failed to connect to {platform_id}")
                
                except Exception as e:
                    logger.error(f"Error connecting to {platform_id}: {e}")
            else:
                logger.warning(f"Unsupported platform type: {platform_type}")
    
    def disconnect_platforms(self):
        """Disconnect from all connected smart home platforms"""
        for platform_id in list(self.active_connections.keys()):
            try:
                platform_type = self.active_connections[platform_id]["type"]
                if platform_type in self.platform_handlers:
                    handler = self.platform_handlers[platform_type]
                    handler("disconnect", self.config["platforms"].get(platform_id, {}))
                
                del self.active_connections[platform_id]
                logger.info(f"Disconnected from {platform_id}")
            
            except Exception as e:
                logger.error(f"Error disconnecting from {platform_id}: {e}")
    
    def start_polling(self):
        """Start background polling for device states"""
        if self.polling_thread and self.polling_thread.is_alive():
            logger.info("Polling already active")
            return
        
        self.polling_active = True
        self.polling_thread = threading.Thread(target=self._polling_worker, daemon=True)
        self.polling_thread.start()
        logger.info(f"Started polling thread with interval {self.config['polling_interval']} seconds")
    
    def stop_polling(self):
        """Stop background polling"""
        self.polling_active = False
        if self.polling_thread:
            self.polling_thread.join(timeout=2.0)
            logger.info("Stopped polling thread")
    
    def _polling_worker(self):
        """Background worker for polling device states"""
        while self.polling_active:
            try:
                self.update_all_device_states()
            except Exception as e:
                logger.error(f"Error in polling worker: {e}")
            
            # Sleep for the configured interval
            time.sleep(self.config["polling_interval"])
    
    def update_all_device_states(self):
        """Update states for all devices"""
        for device_id, device_config in self.config["devices"].items():
            try:
                self.get_device_state(device_id)
            except Exception as e:
                if self.config["debug_mode"]:
                    logger.error(f"Error updating state for device {device_id}: {e}")
    
    def discover_devices(self, platform_id=None):
        """Discover devices on specified platform or all platforms"""
        discovered_devices = {}
        
        # If platform_id is specified, only discover on that platform
        if platform_id:
            if platform_id in self.config["platforms"]:
                platform_config = self.config["platforms"][platform_id]
                platform_type = platform_config.get("type")
                
                if platform_type in self.platform_handlers:
                    handler = self.platform_handlers[platform_type]
                    devices = handler("discover", platform_config)
                    discovered_devices[platform_id] = devices
                else:
                    logger.warning(f"Unsupported platform type: {platform_type}")
            else:
                logger.warning(f"Platform {platform_id} not configured")
        
        # Otherwise discover on all platforms
        else:
            for platform_id, platform_config in self.config["platforms"].items():
                platform_type = platform_config.get("type")
                
                if platform_type in self.platform_handlers:
                    try:
                        handler = self.platform_handlers[platform_type]
                        devices = handler("discover", platform_config)
                        discovered_devices[platform_id] = devices
                    except Exception as e:
                        logger.error(f"Error discovering devices on {platform_id}: {e}")
                else:
                    logger.warning(f"Unsupported platform type: {platform_type}")
        
        # Add discovered devices to configuration
        for platform_id, devices in discovered_devices.items():
            for device in devices:
                device_id = device.get("id")
                if device_id and device_id not in self.config["devices"]:
                    self.config["devices"][device_id] = {
                        "name": device.get("name", device_id),
                        "type": device.get("type"),
                        "platform": platform_id,
                        "room": device.get("room", "Unknown"),
                        "capabilities": device.get("capabilities", []),
                        "discovered": True,
                        "discovery_time": datetime.now().isoformat()
                    }
        
        return discovered_devices
    
    def get_device_state(self, device_id):
        """Get current state of a device"""
        if device_id not in self.config["devices"]:
            logger.warning(f"Device {device_id} not found")
            return None
        
        device_config = self.config["devices"][device_id]
        platform_id = device_config.get("platform")
        
        if not platform_id or platform_id not in self.config["platforms"]:
            logger.warning(f"Platform not specified for device {device_id}")
            return None
        
        platform_config = self.config["platforms"][platform_id]
        platform_type = platform_config.get("type")
        
        if platform_type not in self.platform_handlers:
            logger.warning(f"Unsupported platform type: {platform_type}")
            return None
        
        try:
            handler = self.platform_handlers[platform_type]
            state = handler("get_state", platform_config, device_config)
            
            # Update device state cache
            if state is not None:
                self.device_states[device_id] = {
                    "state": state,
                    "last_updated": datetime.now().isoformat()
                }
            
            return state
        
        except Exception as e:
            logger.error(f"Error getting state for device {device_id}: {e}")
            return None
    
    def set_device_state(self, device_id, state):
        """Set state of a device"""
        if device_id not in self.config["devices"]:
            logger.warning(f"Device {device_id} not found")
            return False
        
        device_config = self.config["devices"][device_id]
        platform_id = device_config.get("platform")
        
        if not platform_id or platform_id not in self.config["platforms"]:
            logger.warning(f"Platform not specified for device {device_id}")
            return False
        
        platform_config = self.config["platforms"][platform_id]
        platform_type = platform_config.get("type")
        
        if platform_type not in self.platform_handlers:
            logger.warning(f"Unsupported platform type: {platform_type}")
            return False
        
        try:
            handler = self.platform_handlers[platform_type]
            success = handler("set_state", platform_config, device_config, state)
            
            # Update device state cache if successful
            if success:
                if device_id not in self.device_states:
                    self.device_states[device_id] = {}
                
                self.device_states[device_id]["state"] = state
                self.device_states[device_id]["last_updated"] = datetime.now().isoformat()
            
            return success
        
        except Exception as e:
            logger.error(f"Error setting state for device {device_id}: {e}")
            return False
    
    def execute_scene(self, scene_id):
        """Execute a predefined scene"""
        if scene_id not in self.config["scenes"]:
            logger.warning(f"Scene {scene_id} not found")
            return False
        
        scene_config = self.config["scenes"][scene_id]
        device_states = scene_config.get("device_states", {})
        
        success = True
        for device_id, state in device_states.items():
            if not self.set_device_state(device_id, state):
                success = False
        
        return success
    
    def control_room(self, room_id, command, value=None):
        """Control all devices in a room with a single command"""
        if room_id not in self.config["rooms"]:
            logger.warning(f"Room {room_id} not found")
            return False
        
        room_config = self.config["rooms"][room_id]
        device_ids = room_config.get("devices", [])
        
        # Find all devices in the room if not explicitly listed
        if not device_ids:
            for device_id, device_config in self.config["devices"].items():
                if device_config.get("room") == room_id:
                    device_ids.append(device_id)
        
        success = True
        for device_id in device_ids:
            device_config = self.config["devices"].get(device_id)
            if not device_config:
                continue
            
            device_type = device_config.get("type")
            
            # Apply command based on device type
            if command == "turn_on" and "power" in device_config.get("capabilities", []):
                if not self.set_device_state(device_id, {"power": "on"}):
                    success = False
            
            elif command == "turn_off" and "power" in device_config.get("capabilities", []):
                if not self.set_device_state(device_id, {"power": "off"}):
                    success = False
            
            elif command == "set_brightness" and "brightness" in device_config.get("capabilities", []):
                if device_type == DeviceType.LIGHT.value and value is not None:
                    if not self.set_device_state(device_id, {"brightness": value}):
                        success = False
            
            elif command == "set_temperature" and "temperature" in device_config.get("capabilities", []):
                if device_type == DeviceType.THERMOSTAT.value and value is not None:
                    if not self.set_device_state(device_id, {"target_temperature": value}):
                        success = False
        
        return success
    
    def add_device(self, device_config):
        """Add a new device to the configuration"""
        device_id = device_config.get("id")
        if not device_id:
            logger.warning("Device ID is required")
            return False
        
        if device_id in self.config["devices"]:
            logger.warning(f"Device {device_id} already exists")
            return False
        
        self.config["devices"][device_id] = device_config
        logger.info(f"Added device {device_id}")
        return True
    
    def remove_device(self, device_id):
        """Remove a device from the configuration"""
        if device_id not in self.config["devices"]:
            logger.warning(f"Device {device_id} not found")
            return False
        
        del self.config["devices"][device_id]
        if device_id in self.device_states:
            del self.device_states[device_id]
        
        logger.info(f"Removed device {device_id}")
        return True
    
    def add_platform(self, platform_id, platform_config):
        """Add a new platform to the configuration"""
        if platform_id in self.config["platforms"]:
            logger.warning(f"Platform {platform_id} already exists")
            return False
        
        platform_type = platform_config.get("type")
        if platform_type not in [p.value for p in PlatformType]:
            logger.warning(f"Unsupported platform type: {platform_type}")
            return False
        
        self.config["platforms"][platform_id] = platform_config
        logger.info(f"Added platform {platform_id}")
        return True
    
    def remove_platform(self, platform_id):
        """Remove a platform from the configuration"""
        if platform_id not in self.config["platforms"]:
            logger.warning(f"Platform {platform_id} not found")
            return False
        
        # Disconnect if connected
        if platform_id in self.active_connections:
            platform_type = self.active_connections[platform_id]["type"]
            if platform_type in self.platform_handlers:
                handler = self.platform_handlers[platform_type]
                handler("disconnect", self.config["platforms"][platform_id])
            
            del self.active_connections[platform_id]
        
        # Remove platform
        del self.config["platforms"][platform_id]
        
        # Remove devices associated with this platform
        for device_id in list(self.config["devices"].keys()):
            if self.config["devices"][device_id].get("platform") == platform_id:
                del self.config["devices"][device_id]
                if device_id in self.device_states:
                    del self.device_states[device_id]
        
        logger.info(f"Removed platform {platform_id}")
        return True
    
    def add_room(self, room_id, room_config):
        """Add a new room to the configuration"""
        if room_id in self.config["rooms"]:
            logger.warning(f"Room {room_id} already exists")
            return False
        
        self.config["rooms"][room_id] = room_config
        logger.info(f"Added room {room_id}")
        return True
    
    def remove_room(self, room_id):
        """Remove a room from the configuration"""
        if room_id not in self.config["rooms"]:
            logger.warning(f"Room {room_id} not found")
            return False
        
        del self.config["rooms"][room_id]
        logger.info(f"Removed room {room_id}")
        return True
    
    def add_scene(self, scene_id, scene_config):
        """Add a new scene to the configuration"""
        if scene_id in self.config["scenes"]:
            logger.warning(f"Scene {scene_id} already exists")
            return False
        
        self.config["scenes"][scene_id] = scene_config
        logger.info(f"Added scene {scene_id}")
        return True
    
    def remove_scene(self, scene_id):
        """Remove a scene from the configuration"""
        if scene_id not in self.config["scenes"]:
            logger.warning(f"Scene {scene_id} not found")
            return False
        
        del self.config["scenes"][scene_id]
        logger.info(f"Removed scene {scene_id}")
        return True
    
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
            
            # Update smart home section
            full_config["smart_home"] = self.config
            
            # Save updated config
            with open(config_path, 'w') as f:
                json.dump(full_config, f, indent=4)
                
            logger.info(f"Smart home configuration saved to {config_path}")
            return True
        except Exception as e:
            logger.error(f"Error saving smart home config: {e}")
            return False
    
    # Platform-specific handlers
    def _handle_philips_hue(self, action, platform_config, device_config=None, state=None):
        """Handle Philips Hue platform actions"""
        bridge_ip = platform_config.get("bridge_ip")
        username = platform_config.get("username")
        
        if not bridge_ip or not username:
            logger.warning("Philips Hue bridge IP and username are required")
            return False if action != "discover" else []
        
        base_url = f"http://{bridge_ip}/api/{username}"
        
        try:
            if action == "connect":
                # Test connection to bridge
                response = requests.get(f"{base_url}/config", timeout=self.config["command_timeout"])
                return response.status_code == 200
            
            elif action == "disconnect":
                # No specific disconnect action needed for Hue
                return True
            
            elif action == "discover":
                # Discover lights
                response = requests.get(f"{base_url}/lights", timeout=self.config["command_timeout"])
                if response.status_code != 200:
                    return []
                
                lights_data = response.json()
                discovered_devices = []
                
                for light_id, light_data in lights_data.items():
                    discovered_devices.append({
                        "id": f"hue_light_{light_id}",
                        "name": light_data.get("name", f"Hue Light {light_id}"),
                        "type": DeviceType.LIGHT.value,
                        "platform": platform_config.get("id"),
                        "capabilities": ["power", "brightness", "color"],
                        "hue_id": light_id
                    })
                
                return discovered_devices
            
            elif action == "get_state":
                # Get light state
                hue_id = device_config.get("hue_id")
                if not hue_id:
                    logger.warning("Hue light ID not specified")
                    return None
                
                response = requests.get(f"{base_url}/lights/{hue_id}", timeout=self.config["command_timeout"])
                if response.status_code != 200:
                    return None
                
                light_data = response.json()
                light_state = light_data.get("state", {})
                
                return {
                    "power": "on" if light_state.get("on") else "off",
                    "brightness": int(light_state.get("bri", 0) / 254 * 100) if "bri" in light_state else 0,
                    "hue": light_state.get("hue"),
                    "saturation": light_state.get("sat"),
                    "color_temp": light_state.get("ct")
                }
            
            elif action == "set_state":
                # Set light state
                hue_id = device_config.get("hue_id")
                if not hue_id:
                    logger.warning("Hue light ID not specified")
                    return False
                
                hue_state = {}
                
                # Convert generic state to Hue-specific state
                if "power" in state:
                    hue_state["on"] = state["power"] == "on"
                
                if "brightness" in state:
                    # Convert 0-100 to 0-254
                    brightness = max(0, min(100, state["brightness"]))
                    hue_state["bri"] = int(brightness / 100 * 254)
                
                if "color" in state:
                    # Handle color (simplified)
                    pass
                
                response = requests.put(
                    f"{base_url}/lights/{hue_id}/state",
                    json=hue_state,
                    timeout=self.config["command_timeout"]
                )
                
                return response.status_code == 200
        
        except requests.exceptions.RequestException as e:
            logger.error(f"Philips Hue request error: {e}")
            return False if action != "discover" else []
        
        except Exception as e:
            logger.error(f"Philips Hue error: {e}")
            return False if action != "discover" else []
    
    def _handle_lifx(self, action, platform_config, device_config=None, state=None):
        """Handle LIFX platform actions"""
        api_key = platform_config.get("api_key")
        
        if not api_key:
            logger.warning("LIFX API key is required")
            return False if action != "discover" else []
        
        headers = {
            "Authorization": f"Bearer {api_key}"
        }
        
        try:
            if action == "connect":
                # Test connection
                response = requests.get(
                    "https://api.lifx.com/v1/lights/all",
                    headers=headers,
                    timeout=self.config["command_timeout"]
                )
                return response.status_code == 200
            
            elif action == "disconnect":
                # No specific disconnect action needed for LIFX
                return True
            
            elif action == "discover":
                # Discover lights
                response = requests.get(
                    "https://api.lifx.com/v1/lights/all",
                    headers=headers,
                    timeout=self.config["command_timeout"]
                )
                
                if response.status_code != 200:
                    return []
                
                lights_data = response.json()
                discovered_devices = []
                
                for light in lights_data:
                    discovered_devices.append({
                        "id": f"lifx_{light.get('id')}",
                        "name": light.get("label", "LIFX Light"),
                        "type": DeviceType.LIGHT.value,
                        "platform": platform_config.get("id"),
                        "capabilities": ["power", "brightness", "color"],
                        "lifx_id": light.get("id")
                    })
                
                return discovered_devices
            
            elif action == "get_state":
                # Get light state
                lifx_id = device_config.get("lifx_id")
                if not lifx_id:
                    logger.warning("LIFX light ID not specified")
                    return None
                
                response = requests.get(
                    f"https://api.lifx.com/v1/lights/id:{lifx_id}",
                    headers=headers,
                    timeout=self.config["command_timeout"]
                )
                
                if response.status_code != 200:
                    return None
                
                light_data = response.json()[0] if response.json() else {}
                
                return {
                    "power": light_data.get("power", "off"),
                    "brightness": round(light_data.get("brightness", 0) * 100),
                    "color": light_data.get("color", {})
                }
            
            elif action == "set_state":
                # Set light state
                lifx_id = device_config.get("lifx_id")
                if not lifx_id:
                    logger.warning("LIFX light ID not specified")
                    return False
                
                lifx_state = {}
                
                # Convert generic state to LIFX-specific state
                if "power" in state:
                    lifx_state["power"] = state["power"]
                
                if "brightness" in state:
                    # Convert 0-100 to 0-1
                    brightness = max(0, min(100, state["brightness"]))
                    lifx_state["brightness"] = brightness / 100
                
                if "color" in state:
                    lifx_state["color"] = state["color"]
                
                response = requests.put(
                    f"https://api.lifx.com/v1/lights/id:{lifx_id}/state",
                    headers=headers,
                    json=lifx_state,
                    timeout=self.config["command_timeout"]
                )
                
                return response.status_code == 200 or response.status_code == 207
        
        except requests.exceptions.RequestException as e:
            logger.error(f"LIFX request error: {e}")
            return False if action != "discover" else []
        
        except Exception as e:
            logger.error(f"LIFX error: {e}")
            return False if action != "discover" else []
    
    # Placeholder handlers for other platforms
    def _handle_tp_link(self, action, platform_config, device_config=None, state=None):
        """Handle TP-Link platform actions (placeholder)"""
        logger.info(f"TP-Link {action} not fully implemented")
        return False if action != "discover" else []
    
    def _handle_nest(self, action, platform_config, device_config=None, state=None):
        """Handle Nest platform actions (placeholder)"""
        logger.info(f"Nest {action} not fully implemented")
        return False if action != "discover" else []
    
    def _handle_ecobee(self, action, platform_config, device_config=None, state=None):
        """Handle Ecobee platform actions (placeholder)"""
        logger.info(f"Ecobee {action} not fully implemented")
        return False if action != "discover" else []
    
    def _handle_smartthings(self, action, platform_config, device_config=None, state=None):
        """Handle SmartThings platform actions (placeholder)"""
        logger.info(f"SmartThings {action} not fully implemented")
        return False if action != "discover" else []
    
    def _handle_wemo(self, action, platform_config, device_config=None, state=None):
        """Handle Wemo platform actions (placeholder)"""
        logger.info(f"Wemo {action} not fully implemented")
        return False if action != "discover" else []
    
    def _handle_tuya(self, action, platform_config, device_config=None, state=None):
        """Handle Tuya platform actions (placeholder)"""
        logger.info(f"Tuya {action} not fully implemented")
        return False if action != "discover" else []
    
    def _handle_homekit(self, action, platform_config, device_config=None, state=None):
        """Handle HomeKit platform actions (placeholder)"""
        logger.info(f"HomeKit {action} not fully implemented")
        return False if action != "discover" else []
    
    def _handle_generic(self, action, platform_config, device_config=None, state=None):
        """Handle generic platform actions (for custom integrations)"""
        logger.info(f"Generic platform {action}")
        
        if action == "connect":
            return True
        
        elif action == "disconnect":
            return True
        
        elif action == "discover":
            return []
        
        elif action == "get_state":
            return {"power": "unknown"}
        
        elif action == "set_state":
            return False
        
        return False

# Example usage
if __name__ == "__main__":
    # Create instance with default settings
    smart_home = SmartHomeControl()
    
    # Example: Add a Philips Hue platform
    smart_home.add_platform("hue_bridge", {
        "type": PlatformType.PHILIPS_HUE.value,
        "bridge_ip": "192.168.1.100",
        "username": "your_hue_username"
    })
    
    # Example: Discover devices
    # devices = smart_home.discover_devices("hue_bridge")
    # print(f"Discovered {len(devices.get('hue_bridge', []))} devices")
    
    # Example: Control a light
    # smart_home.set_device_state("hue_light_1", {"power": "on", "brightness": 50})
    
    # Example: Execute a scene
    # smart_home.add_scene("evening", {
    #     "name": "Evening Mode",
    #     "device_states": {
    #         "hue_light_1": {"power": "on", "brightness": 30},
    #         "hue_light_2": {"power": "on", "brightness": 20}
    #     }
    # })
    # smart_home.execute_scene("evening")
    
    # Clean up
    smart_home.disconnect_platforms()
    smart_home.stop_polling()