import webbrowser
import datetime
import engine
import os
import subprocess

def tell_time():
    """Tells the current time."""
    time = datetime.datetime.now().strftime("%I:%M %p")
    engine.speak(f"The current time is {time}")

def open_website(command):
    """Opens a website or performs a web search."""
    known_sites = {
        'youtube': 'https://www.youtube.com',
        'google': 'https://www.google.com',
        'github': 'https://www.github.com',
        'gmail': 'https://mail.google.com',
    }

    # First, check for a command to open a known site
    for site, url in known_sites.items():
        if f"open {site}" in command:
            engine.speak(f"Opening {site}")
            webbrowser.open(url)
            return

    # Next, check for a search command
    if "search for" in command:
        query = command.replace("search for", "").strip()
        url = f"https://www.google.com/search?q={query}"
        engine.speak(f"Here are the search results for {query}")
        webbrowser.open(url)
        return

    # Finally, handle generic "open" commands for other sites
    if "open" in command:
        try:
            domain = command.split("open", 1)[1].strip().split()[0]
            if '.' not in domain:
                domain += '.com'
            url = f"https://www.{domain}"
            engine.speak(f"Opening {domain}")
            webbrowser.open(url)
        except IndexError:
            engine.speak("Sorry, I didn't catch which website to open.")
        return

    engine.speak("Sorry, I can't perform that web action.")

# IMPORTANT: You may need to update these paths to match your system!
app_paths = {
    'code': r'C:\Users\asus\AppData\Local\Programs\Microsoft VS Code\Code.exe',
    'github local': r'C:\Users\asus\AppData\Local\GitHubDesktop\GitHubDesktop.exe',
    'edge': r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    'explorer': 'explorer.exe',
    'music': r'C:\Program Files\Google\Chrome\Application\chrome.exe --app-id=cinhimbnkkaeohfgghhklpknlkffjgod',
    'chrome': r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    'cursor': r'C:\Users\asus\AppData\Local\Programs\Cursor\Cursor.exe',
    'store': 'start shell:AppsFolder\Microsoft.WindowsStore_8wekyb3d8bbwe!App',
    'panel': 'control.exe',
    'copilot': 'start ms-edge-copilot:',
}

def open_folder_in_vscode(folder_path):
    """Opens the specified folder in Visual Studio Code."""
    code_path = app_paths.get('code')
    if not code_path:
        engine.speak("VS Code path is not set in app_paths.")
        return
    if not os.path.isdir(folder_path):
        engine.speak(f"The folder {folder_path} does not exist.")
        return
    try:
        subprocess.Popen([code_path, folder_path])
        engine.speak(f"Opening folder {folder_path} in VS Code.")
    except Exception as e:
        engine.speak("Failed to open folder in VS Code.")
        print(f"Error: {e}")

def open_app(command):
    """Opens a desktop application based on the command."""
    app_to_open = command.replace("open", "").strip()

    # Check for folder open in VS Code
    if app_to_open.startswith("folder") and "in vscode" in app_to_open:
        parts = app_to_open.split()
        try:
            folder_index = parts.index("folder") + 1
            in_index = parts.index("in")
            folder_path = " ".join(parts[folder_index:in_index])
            open_folder_in_vscode(folder_path)
            return
        except Exception as e:
            engine.speak("Sorry, I couldn't parse the folder path to open in VS Code.")
            print(f"Error: {e}")
            return

    if app_to_open in app_paths:
        engine.speak(f"Opening {app_to_open}")
        app_path = app_paths[app_to_open]
        try:
            if app_path.startswith('start '):
                # For shell commands like UWP apps
                subprocess.run(app_path, shell=True, check=True)
            else:
                # For standard executables
                os.startfile(app_path)
        except FileNotFoundError:
            engine.speak(f"Sorry, I couldn't find {app_to_open}. Please check the path in your script.")
        except Exception as e:
            engine.speak(f"An error occurred while opening {app_to_open}.")
            print(f"Error: {e}")
    else:
        engine.speak("Sorry, I don't know how to open that application.")