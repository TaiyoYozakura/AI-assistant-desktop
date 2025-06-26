import engine
import datetime
import commands  # Import the commands module
from commands import app_paths # Import the app_paths dictionary

def greet_user():
    """Greets the user according to the time of day."""
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        greeting = "Good Morning!"
    elif 12 <= hour < 18:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"
    engine.speak(f"{greeting} I am JARVIS. How can I assist you today?")

def main():
    """The main function to run the assistant."""
    greet_user()
    while True:
        command = engine.listen()

        if not command:
            continue

        # --- Command Logic ---
        if "goodbye" in command or "exit" in command or "quit" in command:
            engine.speak("Goodbye! Have a great day.")
            break
        elif 'time' in command:
            commands.tell_time()
        
        # --- New, more specific command logic ---
        # 1. Check if the command is to open a known application
        app_to_open = None
        for app_name in app_paths.keys():
            if app_name in command:
                app_to_open = app_name
                break # Found the app, no need to check further

        if app_to_open:
            commands.open_app(command)
        # 2. If not an app, check for websites or web searches
        elif 'open' in command or 'search for' in command:
            commands.open_website(command)
        else:
            engine.speak("Sorry, I'm not sure how to help with that yet.")

if __name__ == '__main__':
    main()