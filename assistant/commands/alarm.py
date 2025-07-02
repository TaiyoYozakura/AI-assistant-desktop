import threading
import time
from datetime import datetime
from assistant import logger, voice

alarms = set()
alarm_threads = {}

def set_alarm(alarm_time, message):
    if alarm_time in alarms:
        voice.speak("Alarm already set for this time.")
        return
    alarms.add(alarm_time)
    t = threading.Thread(target=alarm_thread, args=(alarm_time, message), daemon=True)
    alarm_threads[alarm_time] = t
    t.start()
    logger.info(f"Alarm set for {alarm_time}.")
    voice.speak(f"Alarm set for {alarm_time}.")

def alarm_thread(alarm_time, message):
    while True:
        now = datetime.now().strftime('%H:%M')
        if now == alarm_time:
            voice.speak(f"Alarm! {message}")
            logger.info(f"Alarm triggered: {message}")
            break
        time.sleep(20)
    alarms.discard(alarm_time)
    alarm_threads.pop(alarm_time, None) 