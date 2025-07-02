from win10toast import ToastNotifier
from assistant import logger

toaster = ToastNotifier()

def notify(title, msg):
    try:
        toaster.show_toast(title, msg, duration=5)
        logger.info(f"Notification: {title} - {msg}")
    except Exception as e:
        logger.error(f"Notification error: {e}") 