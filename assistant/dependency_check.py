REQUIRED_PACKAGES = [
    'speech_recognition', 'pyttsx3', 'pyaudio', 'flask', 'win10toast', 'psutil',
    'googletrans', 'wikipedia', 'pyautogui', 'requests', 'plyer'
]

# Special case for pywin32

def check_dependencies():
    missing = []
    for pkg in REQUIRED_PACKAGES:
        try:
            __import__(pkg.replace('-', '_'))
        except ImportError:
            missing.append(pkg)
    # Check for pywin32 by trying to import win32api
    try:
        import win32api
    except ImportError:
        missing.append('pywin32')
    return missing 