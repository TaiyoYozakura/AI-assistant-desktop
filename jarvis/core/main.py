import datetime
import time
# Remove the problematic email import that causes circular import
# from email import message
import webbrowser
from numpy import tile
import pyttsx3
import speech_recognition
import requests
from bs4 import BeautifulSoup
import os
import pyautogui
import random
from plyer import notification
from pygame import mixer
import speedtest
# Import modules only when needed to avoid startup listening
# from greeting import greetMe
# from focus_graph import focus_graph
# from translator import translategl
# from app_manager import openappweb
# from app_manager import closeappweb
# from search import searchGoogle
# from search import searchYoutube
# from search import searchWikipedia
# from news_reader import latestnews
# from calculator import WolfRamAlpha
# from calculator import Calc
# from whatsapp_sender import sendMessage
import sys
import os

# Add utils directory to path for importing config manager
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'utils'))
from config_manager import config

# Add features directory to path for importing
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'features'))

# Password check at the very beginning
def check_password():
    max_attempts = config.get('authentication.max_login_attempts', 3)
    print("\n🔐 JARVIS Authentication")
    print("=" * 40)
    
    for i in range(max_attempts):
        if i == 0:
            print("💡 Default password is: scientificoder")
        
        try:
            a = input(f"Enter Password (Attempt {i+1}/{max_attempts}): ")
            stored_password = config.get_password()
            
            if a == stored_password:
                print("✅ WELCOME SIR! JARVIS is now listening for commands...")
                print("🎤 Say 'Arise' to wake up JARVIS")
                return True
            elif i == max_attempts - 1:
                print("❌ Access denied. Exiting...")
                exit()
            else:
                print("❌ Incorrect password. Try again...")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            exit()
        except Exception as e:
            print(f"❌ Error: {e}")
            if i == max_attempts - 1:
                exit()
    
    return False

#from INTRO import play_gif
#play_gif

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
rate = engine.setProperty("rate", config.get_speech_rate())

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def takeCommand():
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source,0,4)

    try:
        print("Understanding..")
        query  = r.recognize_google(audio,language='en-in')
        print(f"You Said: {query}\n")
    except Exception as e:
        print("Say that again")
        return "None"
    return query

def alarm(query):
    timehere = open("jarvis/config/alarm_time.txt", "a")
    timehere.write(query)
    timehere.close()
    os.startfile("jarvis/core/alarm.py")

def process_command(query, is_active_mode=True):
    """Process voice commands - can be called in both active and sleep modes"""
    
    # Basic conversation commands (always available)
    if "hello" in query:
        speak("Hello sir, how are you ?")
        return True
    elif "i am fine" in query:
        speak("that's great, sir")
        return True
    elif "how are you" in query:
        speak("Perfect, sir")
        return True
    elif "thank you" in query:
        speak("you are welcome, sir")
        return True
    elif config.get_wake_word() in query:
        if not is_active_mode:
            speak("Active")
            from greeting import greetMe
            greetMe()
            return True
        return True
    
    # If in sleep mode, only process wake word and basic commands
    if not is_active_mode:
        return False
    
    # Full command processing (only in active mode)
    #################### JARVIS: The Trilogy 2.0 #####################
    
    if "change password" in query:
        speak("What's the new password")
        new_pw = input("Enter the new password\n")
        config.set('authentication.password', new_pw)
        if config.save_config():
            speak("Done sir")
            speak(f"Your new password is {new_pw}")
        else:
            speak("Error saving password")
        return True

    elif "schedule my day" in query:
        tasks = [] #Empty list 
        speak("Do you want to clear old tasks (Plz speak YES or NO)")
        query = takeCommand().lower()
        if "yes" in query:
            file = open("jarvis/config/tasks.txt","w")
            file.write(f"")
            file.close()
            no_tasks = int(input("Enter the no. of tasks :- "))
            i = 0
            for i in range(no_tasks):
                tasks.append(input("Enter the task :- "))
                file = open("jarvis/config/tasks.txt","a")
                file.write(f"{i}. {tasks[i]}\n")
                file.close()
        elif "no" in query:
            i = 0
            no_tasks = int(input("Enter the no. of tasks :- "))
            for i in range(no_tasks):
                tasks.append(input("Enter the task :- "))
                file = open("jarvis/config/tasks.txt","a")
                file.write(f"{i}. {tasks[i]}\n")
                file.close()
        return True

    elif "show my schedule" in query:
        file = open("jarvis/config/tasks.txt","r")
        content = file.read()
        file.close()
        mixer.init()
        mixer.music.load("jarvis/media/audio/notification.mp3")
        mixer.music.play()
        notification.notify(
            title = "My schedule :-",
            message = content,
            timeout = 15
        )
        return True

    elif "focus mode" in query:
        a = int(input("Are you sure that you want to enter focus mode :- [1 for YES / 2 for NO "))
        if (a==1):
            speak("Entering the focus mode....")
            os.startfile("jarvis/core/focus_mode.py")
            exit()
        return True

    elif "show my focus" in query:
        from focus_graph import focus_graph
        focus_graph()
        return True

    elif "translate" in query:
        query = query.replace("jarvis","")
        query = query.replace("translate","")
        from translator import translategl
        translategl(query)
        return True

    elif "open" in query:   #EASY METHOD
        import pyautogui
        query = query.replace("open","")
        query = query.replace("jarvis","")
        pyautogui.press("super")
        pyautogui.typewrite(query)
        pyautogui.sleep(2)
        pyautogui.press("enter")
        return True
                     
    elif "internet speed" in query:
        wifi  = speedtest.Speedtest()
        upload_net = wifi.upload()/1048576         #Megabyte = 1024*1024 Bytes
        download_net = wifi.download()/1048576
        print("Wifi Upload Speed is", upload_net)
        print("Wifi download speed is ",download_net)
        speak(f"Wifi download speed is {download_net}")
        speak(f"Wifi Upload speed is {upload_net}")
        return True

    elif "ipl score" in query:
        from plyer import notification  #pip install plyer
        import requests #pip install requests
        from bs4 import BeautifulSoup #pip install bs4
        url = "https://www.cricbuzz.com/"
        page = requests.get(url)
        soup = BeautifulSoup(page.text,"html.parser")
        team1 = soup.find_all(class_ = "cb-ovr-flo cb-hmscg-tm-nm")[0].get_text()
        team2 = soup.find_all(class_ = "cb-ovr-flo cb-hmscg-tm-nm")[1].get_text()
        team1_score = soup.find_all(class_ = "cb-ovr-flo")[8].get_text()
        team2_score = soup.find_all(class_ = "cb-ovr-flo")[10].get_text()

        a = print(f"{team1} : {team1_score}")
        b = print(f"{team2} : {team2_score}")

        notification.notify(
            title = "IPL SCORE :- ",
            message = f"{team1} : {team1_score}\n {team2} : {team2_score}",
            timeout = 15
        )
        return True
    
    elif "play a game" in query:
        from game import game_play
        game_play()
        return True

    elif "screenshot" in query:
         import pyautogui #pip install pyautogui
         im = pyautogui.screenshot()
         im.save("jarvis/media/images/ss.jpg")
         return True

    elif "click my photo" in query:
        import pyautogui
        pyautogui.press("super")
        pyautogui.typewrite("camera")
        pyautogui.press("enter")
        pyautogui.sleep(2)
        speak("SMILE")
        pyautogui.press("enter")
        return True

    elif "tired" in query:
        speak("Playing music")
        a = (1,2,3)
        b = random.choice(a)
        if b==1:
            webbrowser.open("https://www.youtube.com/watch?v=E3jOYQGu1uw&t=1246s&ab_channel=scientificoder")
        return True

    elif "pause" in query:
        pyautogui.press("k")
        speak("video paused")
        return True
    elif "play" in query:
        pyautogui.press("k")
        speak("video played")
        return True
    elif "mute" in query:
        pyautogui.press("m")
        speak("video muted")
        return True

    elif "volume up" in query:
        from keyboard import volumeup
        speak("Volume up")
        volumeup()
        return True
    elif "volume down" in query:
        from keyboard import volumedown
        speak("Volume down")
        volumedown()
        return True

    elif "open" in query:
        from app_manager import openappweb
        openappweb(query)
        return True
    elif "close" in query:
        from app_manager import closeappweb
        closeappweb(query)
        return True

    elif "google" in query:
        from search import searchGoogle
        searchGoogle(query)
        return True
    elif "youtube" in query:
        from search import searchYoutube
        searchYoutube(query)
        return True
    elif "wikipedia" in query:
        from search import searchWikipedia
        searchWikipedia(query)
        return True

    elif "news" in query:
        from news_reader import latestnews
        latestnews()
        return True

    elif "calculate" in query:
        query = query.replace("calculate","")
        query = query.replace("jarvis","")
        from calculator import Calc
        Calc(query)
        return True

    elif "whatsapp" in query:
        from whatsapp_sender import sendMessage
        sendMessage()
        return True

    elif "create github repository" in query or "create github repo" in query or "make github repository" in query:
        try:
            from github_repo import create_github_repository
            create_github_repository()
        except ImportError as e:
            speak("GitHub repository feature not available. Please check the installation.")
            print(f"Import error: {e}")
        except Exception as e:
            speak("An error occurred while creating the GitHub repository.")
            print(f"Error: {e}")
        return True

    elif "temperature" in query:
        search = "temperature in delhi"
        url = f"https://www.google.com/search?q={search}"
        r  = requests.get(url)
        data = BeautifulSoup(r.text,"html.parser")
        temp = data.find("div", class_ = "BNeawe").text
        speak(f"current{search} is {temp}")
        return True
    elif "weather" in query:
        search = "temperature in delhi"
        url = f"https://www.google.com/search?q={search}"
        r  = requests.get(url)
        data = BeautifulSoup(r.text,"html.parser")
        temp = data.find("div", class_ = "BNeawe").text
        speak(f"current{search} is {temp}")
        return True

    elif "set an alarm" in query:
        print("input time example:- 10 and 10 and 10")
        speak("Set the time")
        a = input("Please tell the time :- ")
        alarm(a)
        speak("Done")
        return True
                   
    elif "the time" in query:
        strTime = datetime.datetime.now().strftime("%H:%M")    
        speak(f"Sir, the time is {strTime}")
        return True
    elif "finally sleep" in query:
        speak("Shutting down")
        print("Exiting JARVIS...")
        exit()

    elif "remember that" in query:
        rememberMessage = query.replace("remember that","")
        rememberMessage = query.replace("jarvis","")
        speak("You told me to remember that"+rememberMessage)
        remember = open("jarvis/config/memory.txt","a")
        remember.write(rememberMessage)
        remember.close()
        return True
    elif "what do you remember" in query:
        remember = open("jarvis/config/memory.txt","r")
        speak("You told me to remember that" + remember.read())
        return True

    elif "shutdown system" in query:
        speak("Shutdown?")
        shutdown = input("Do you wish to shutdown your computer? (yes/no)")
        if shutdown == "yes":
            os.system("shutdown /s /t 1")
        elif shutdown == "no":
            return True

    elif "go to sleep" in query:
        return False

    return False


def main():
    """Main JARVIS function"""
    print("🤖 JARVIS AI Assistant Starting...")
    print("📁 Using reorganized file structure")
    
    # Check if password should be skipped (for development/testing)
    if len(sys.argv) > 1 and sys.argv[1] == "--skip-password":
        print("🔓 Skipping password check (development mode)")
        print("✅ WELCOME SIR! JARVIS is now listening for commands...")
        print("🎤 Say 'Arise' to wake up JARVIS")
    else:
        # Normal password check
        if not check_password():
            return
    
    # Start listening immediately after password check
    print("🎤 JARVIS ready")
    speak("Ready")
    
    # Sleep mode variables
    is_active_mode = True
    last_activity_time = time.time()
    sleep_timeout = config.get_sleep_timeout()  # Get from config
    
    while True:
        query = takeCommand().lower()
        if query == "none":
            # Check if we should enter sleep mode
            current_time = time.time()
            if is_active_mode and (current_time - last_activity_time) > sleep_timeout:
                print("😴 Sleep mode")
                speak("Sleep mode")
                is_active_mode = False
            continue
        
        # Update activity time when command is received
        last_activity_time = time.time()
        
        print(f"Query: '{query}'")
        
        # If 'go to sleep' command, enter sleep mode immediately
        if "go to sleep" in query and is_active_mode:
            print("😴 Sleep mode")
            speak("Sleep mode")
            is_active_mode = False
            continue
        
        # Process the command
        command_processed = process_command(query, is_active_mode)
        
        # If command was processed and we're in active mode, stay active
        if command_processed and is_active_mode:
            continue
        
        # If wake word detected, activate full mode
        if config.get_wake_word() in query and not is_active_mode:
            print(f"{config.get_wake_word().title()} detected")
            is_active_mode = True
            continue
        
        # If in active mode and no command processed, continue listening
        if is_active_mode:
            continue

if __name__ == "__main__":
    main()

 