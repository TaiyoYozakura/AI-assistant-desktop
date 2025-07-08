"""Unit tests for the logging utility."""

import os
import unittest
import logging
from ..utils.logger import setup_logger

class TestLogger(unittest.TestCase):
    def setUp(self):
        """Set up test environment"""
        self.test_logger_name = 'test_logger'
        self.test_log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')
        self.test_log_file = os.path.join(self.test_log_dir, 'test.log')
        
        # Clean up any existing test log file
        if os.path.exists(self.test_log_file):
            os.remove(self.test_log_file)
    
    def test_logger_creation(self):
        """Test logger initialization"""
        logger = setup_logger(self.test_logger_name, self.test_log_file)
        
        self.assertIsInstance(logger, logging.Logger)
        self.assertEqual(logger.name, self.test_logger_name)
        self.assertEqual(logger.level, logging.INFO)
        
        # Test handlers
        self.assertEqual(len(logger.handlers), 2)  # File and console handlers
        self.assertIsInstance(logger.handlers[0], logging.FileHandler)
        self.assertIsInstance(logger.handlers[1], logging.StreamHandler)
    
    def test_log_file_creation(self):
        """Test log file creation and writing"""
        logger = setup_logger(self.test_logger_name, self.test_log_file)
        test_message = 'Test log message'
        
        logger.info(test_message)
        
        self.assertTrue(os.path.exists(self.test_log_file))
        with open(self.test_log_file, 'r') as f:
            log_content = f.read()
            self.assertIn(test_message, log_content)
    
    def test_log_levels(self):
        """Test different logging levels"""
        logger = setup_logger(self.test_logger_name, self.test_log_file, level=logging.DEBUG)
        
        debug_msg = 'Debug message'
        info_msg = 'Info message'
        warning_msg = 'Warning message'
        error_msg = 'Error message'
        
        logger.debug(debug_msg)
        logger.info(info_msg)
        logger.warning(warning_msg)
        logger.error(error_msg)
        
        with open(self.test_log_file, 'r') as f:
            log_content = f.read()
            self.assertIn(debug_msg, log_content)
            self.assertIn(info_msg, log_content)
            self.assertIn(warning_msg, log_content)
            self.assertIn(error_msg, log_content)
    
    def test_auto_log_dir_creation(self):
        """Test automatic creation of logs directory"""
        # Remove logs directory if it exists
        if os.path.exists(self.test_log_dir):
            os.rmdir(self.test_log_dir)
        
        logger = setup_logger(self.test_logger_name)
        
        self.assertTrue(os.path.exists(self.test_log_dir))
    
    def tearDown(self):
        """Clean up test environment"""
        # Remove test log file
        if os.path.exists(self.test_log_file):
            os.remove(self.test_log_file)
        
        # Remove logs directory if empty
        if os.path.exists(self.test_log_dir) and not os.listdir(self.test_log_dir):
            os.rmdir(self.test_log_dir)

if __name__ == '__main__':
    unittest.main()