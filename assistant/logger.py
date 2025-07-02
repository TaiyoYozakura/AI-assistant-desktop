import logging
import sys

def setup_logger(log_path):
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(message)s',
        handlers=[
            logging.FileHandler(log_path, encoding='utf-8'),
            logging.StreamHandler(sys.stdout)
        ]
    )

def info(msg):
    logging.info(msg)

def error(msg):
    logging.error(msg) 