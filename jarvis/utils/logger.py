"""Logging utility for JARVIS A.I."""

import os
import logging
import logging.config
from datetime import datetime
from .config_manager import ConfigManager, DEFAULT_LOGGING_CONFIG

def setup_logger(name, log_file=None, level=None):
    """Set up a logger with configuration from config manager"""
    # Create logs directory if it doesn't exist
    logs_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')
    os.makedirs(logs_dir, exist_ok=True)
    
    # Get config manager instance
    config = ConfigManager()
    
    # Get logging config from config manager or use default
    logging_config = config.get('logging', DEFAULT_LOGGING_CONFIG)
    
    # If no log file specified, create one with timestamp
    if not log_file:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        log_file = os.path.join(logs_dir, f'{name}_{timestamp}.log')
    
    # Update log file path in config
    logging_config['handlers']['file']['filename'] = log_file
    
    # Configure logging
    logging.config.dictConfig(logging_config)
    
    # Get logger
    logger = logging.getLogger(name)
    
    # Override level if specified
    if level is not None:
        logger.setLevel(level)
    
    return logger