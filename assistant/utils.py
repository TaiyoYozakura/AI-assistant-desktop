import os
import ctypes

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def ensure_file(path, default_content=None):
    if not os.path.exists(path):
        with open(path, 'w') as f:
            if default_content is not None:
                f.write(default_content)
    return path

def resolve_path(base, relative):
    return os.path.abspath(os.path.join(base, relative)) 