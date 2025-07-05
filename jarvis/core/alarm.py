import pyttsx3
import datetime
import os 

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate",250)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def alarm():
    """Main alarm function"""
    try:
        extractedtime = open("jarvis/config/alarm_time.txt","rt")
        time = extractedtime.read()
        Time = str(time)
        extractedtime.close()

        deletetime = open("jarvis/config/alarm_time.txt","r+")
        deletetime.truncate(0)
        deletetime.close()

        ring(Time)
    except Exception as e:
        print(f"Alarm error: {e}")

def ring(time):
    timeset = str(time)
    timenow = timeset.replace("jarvis","")
    timenow = timenow.replace("set an alarm","")
    timenow = timenow.replace(" and ",":")
    Alarmtime = str(timenow)
    print(Alarmtime)
    while True:
        currenttime = datetime.datetime.now().strftime("%H:%M:%S")
        if currenttime == Alarmtime:
            speak("Alarm ringing,sir")
            try:
                os.startfile("jarvis/media/audio/music.mp3")
            except:
                print("Music file not found")
        elif currenttime + "00:00:30" == Alarmtime:
            exit()

# Only run if called directly
if __name__ == "__main__":
    alarm()
