from assistant import logger, voice
from assistant.commands import command_parser, apps, websites, tasks, reminders, alarm, screenshot, system, media, translate, weather, wiki, focus, docs
import time
import sys
import getpass
import pvporcupine
import pyaudio
import struct
<<<<<<< HEAD
import json
import speech_recognition as sr
import threading
import logging

def launch_gui_safe(config):
    if not hasattr(launch_gui_safe, 'running') or not launch_gui_safe.running:
        launch_gui_safe.running = True
        try:
            from assistant import gui
            gui.launch_gui(config)
        except Exception as e:
            logging.error(f"Error launching GUI: {e}")
        finally:
            launch_gui_safe.running = False
<<<<<<< HEAD
    print('[DEBUG] Exiting launch_gui_safe')
=======
>>>>>>> parent of d33eb77 (jarvis 1st updte)
=======
>>>>>>> parent of 2d61f6a (updste)

def start_assistant(config):
    logger.info(f"{config['assistant_name']} started. Awaiting voice commands...")
    print(f"Welcome, {config['assistant_name']} is ready!")
    hotword = config['hotword'].lower()
    sleep_mode = False
    last_command_time = time.time()
    porcupine = pvporcupine.create(
        access_key=config['porcupine_access_key'],
        keyword_paths=["assistant/keywords/transcend_en_windows_v3_0_0.ppn"]
    )
    pa = pyaudio.PyAudio()
    stream = pa.open(
        rate=porcupine.sample_rate,
        channels=1,
        format=pyaudio.paInt16,
        input=True,
        frames_per_buffer=porcupine.frame_length)
    try:
        print("Listening for wake word...")
        while True:
            pcm = stream.read(porcupine.frame_length, exception_on_overflow=False)
            pcm = struct.unpack_from("h" * porcupine.frame_length, pcm)
            result = porcupine.process(pcm)
            print("Porcupine result:", result)
            if result >= 0:
                print("Wake word detected!")
                # Wake word detected, listen for command
                command = voice.listen_command()
                if command:
                    print(f"Heard command: {command}")
                    if sleep_mode:
                        sleep_mode = False
                    if hotword in command:
                        command = command.replace(hotword, '').strip()
                    if command in ['exit', 'quit', 'stop']:
                        voice.speak("Goodbye!")
                        logger.info("Assistant stopped by user.")
                        break
                    action, args = command_parser.parse_command(command)
                    try:
                        if action == 'open_app':
                            if len(args) >= 1:
                                apps.open_app(args[0])
                            else:
                                voice.speak("Please specify the app to open.")
                        elif action == 'close_app':
                            if len(args) >= 1:
                                apps.close_app(args[0])
                            else:
                                voice.speak("Please specify the app to close.")
                        elif action == 'open_website':
                            if len(args) >= 1:
                                websites.open_website(args[0])
                            else:
                                voice.speak("Please specify the website to open.")
                        elif action == 'add_task':
                            if len(args) >= 1:
                                tasks.add_task(config, args[0])
                            else:
                                voice.speak("Please specify the task to add.")
                        elif action == 'show_tasks':
                            tasks.show_tasks(config)
                        elif action == 'clear_tasks':
                            tasks.clear_tasks(config)
                        elif action == 'add_reminder':
                            if len(args) >= 1:
                                reminders.add_reminder(config, args[0])
                            else:
                                voice.speak("Please specify the reminder to add.")
                        elif action == 'show_reminders':
                            reminders.show_reminders(config)
                        elif action == 'clear_reminders':
                            reminders.clear_reminders(config)
                        elif action == 'set_alarm':
                            if len(args) >= 2:
                                alarm.set_alarm(args[0], args[1])
                            else:
                                voice.speak("Please specify both time and label for the alarm.")
                        elif action == 'take_screenshot':
                            screenshot.take_screenshot()
                        elif action == 'shutdown':
                            system.shutdown()
                        elif action == 'restart':
                            system.restart()
                        elif action == 'sleep':
                            system.sleep()
                        elif action == 'reload_graphics_driver':
                            system.reload_graphics_driver()
                        elif action == 'translate_text':
                            if len(args) >= 2:
                                translate.translate_text(args[0], args[1])
                            else:
                                voice.speak("Please specify the text and target language.")
                        elif action == 'get_weather':
                            if len(args) >= 1:
                                weather.get_weather(args[0])
                            else:
                                voice.speak("Please specify the city for weather.")
                        elif action == 'get_news':
                            if len(args) >= 1:
                                weather.get_news(args[0])
                            else:
                                weather.get_news('technology')
                        elif action == 'search_wikipedia':
                            if len(args) >= 1:
                                wiki.search_wikipedia(args[0])
                            else:
                                voice.speak("Please specify the search term for Wikipedia.")
                        elif action == 'block_sites':
                            focus.block_sites()
                        elif action == 'unblock_sites':
                            focus.unblock_sites()
                        elif action == 'play_audio':
                            if len(args) >= 1:
                                media.play_audio(args[0])
                            else:
                                voice.speak("Please specify what to play.")
                        elif action == 'open_docs':
                            docs.open_docs()
                        elif action == 'open_commands':
                            docs.open_commands()
                        elif action == 'change_name':
                            if len(args) >= 1:
                                current_pw = getpass.getpass("Please enter your current password to confirm: ")
                                if current_pw != config['password']:
                                    voice.speak("Password verification failed. Name not changed.")
                                    logger.info("Name change attempt failed: incorrect current password.")
                                    continue
                                new_name = args[0]
                                config['assistant_name'] = new_name
                                with open('config.json', 'w') as f:
                                    import json; json.dump(config, f, indent=2)
                                voice.speak(f"Assistant name changed to {new_name}.")
                                logger.info(f"Assistant name changed to {new_name}.")
                            else:
                                voice.speak("Please specify the new name.")
                        elif action == 'change_hotword':
                            if len(args) >= 1:
                                current_pw = getpass.getpass("Please enter your current password to confirm: ")
                                if current_pw != config['password']:
                                    voice.speak("Password verification failed. Hotword not changed.")
                                    logger.info("Hotword change attempt failed: incorrect current password.")
                                    continue
                                new_hotword = args[0]
                                config['hotword'] = new_hotword
                                with open('config.json', 'w') as f:
                                    import json; json.dump(config, f, indent=2)
                                voice.speak(f"Hotword changed to {new_hotword}.")
                                logger.info(f"Hotword changed to {new_hotword}.")
                            else:
                                voice.speak("Please specify the new hotword.")
                        elif action == 'change_password':
                            if len(args) >= 1:
                                current_pw = getpass.getpass("Please enter your current password to confirm: ")
                                if current_pw != config['password']:
                                    voice.speak("Password verification failed. Password not changed.")
                                    logger.info("Password change attempt failed: incorrect current password.")
                                    continue
                                new_password = args[0]
                                config['password'] = new_password
                                with open('config.json', 'w') as f:
                                    import json; json.dump(config, f, indent=2)
                                voice.speak("Password changed.")
                                logger.info("Password changed.")
                            else:
                                voice.speak("Please specify the new password.")
                        elif action == 'goto_sleep':
                            sleep_mode = True
                            continue
                        elif action == 'shutdown_cmd':
                            voice.speak("Shutting down. Goodbye!")
                            logger.info("Assistant shutting down by command.")
                            sys.exit(0)
                        elif action == 'open_gui':
                            from assistant import gui
                            gui.launch_gui(config)
                            break
                        else:
                            voice.speak("Sorry, I didn't understand that command.")
                    except Exception as e:
                        logger.error(f"Error handling command '{command}': {e}")
                        voice.speak("There was an error processing your command.")
            else:
                # Sleep if no command for 3 seconds
                if time.time() - last_command_time > 3:
                    sleep_mode = True
                    continue
    finally:
        stream.stop_stream()
        stream.close()
        pa.terminate()
        porcupine.delete()

if __name__ == "__main__":
    start_assistant({
        'assistant_name': 'Assistant',
        'hotword': 'assistant',
        'password': 'password'
    }) 