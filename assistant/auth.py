import getpass
from assistant import logger

def authenticate(config):
    for _ in range(3):
        password = getpass.getpass(f"Enter password for {config['assistant_name']}: ")
        if password == config['password']:
            logger.info("Authentication successful.")
            return True
        logger.error("Incorrect password.")
    logger.error("Too many failed attempts.")
    return False 