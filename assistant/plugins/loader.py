import os
import importlib.util
from assistant import logger, voice

def load_plugins(plugins_dir):
    plugins = []
    if not os.path.exists(plugins_dir):
        return plugins
    for fname in os.listdir(plugins_dir):
        if fname.endswith('.py') and not fname.startswith('_'):
            path = os.path.join(plugins_dir, fname)
            name = os.path.splitext(fname)[0]
            try:
                spec = importlib.util.spec_from_file_location(name, path)
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                if hasattr(mod, 'register'):
                    plugins.append(mod)
                    logger.info(f"Loaded plugin: {name}")
                else:
                    logger.error(f"Plugin {name} missing register() function.")
            except Exception as e:
                logger.error(f"Failed to load plugin {name}: {e}")
                voice.speak(f"Failed to load plugin {name}.")
    return plugins 