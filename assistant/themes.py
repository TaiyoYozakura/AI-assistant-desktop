THEMES = {
    'default': {'bg': '#181c20', 'fg': '#00fff7', 'accent': '#23272b'},
    'red': {'bg': '#1a0a0a', 'fg': '#ff003c', 'accent': '#2b1818'},
    'green': {'bg': '#0a1a0a', 'fg': '#00ff7a', 'accent': '#182b18'},
    'night': {'bg': '#000000', 'fg': '#00fff7', 'accent': '#23272b'},
    'golden_orange': {'bg': '#2b2110', 'fg': '#ffb300', 'accent': '#3d2a00'},
    'teal': {'bg': '#18332f', 'fg': '#66cdaa', 'accent': '#22443d'},
    'cyan': {'bg': '#112b2b', 'fg': '#00ffff', 'accent': '#1a3d3d'},
}
current_theme = 'default'
def set_theme(name):
    global current_theme
    if name in THEMES:
        current_theme = name
    else:
        current_theme = 'default'
def get_theme():
    return THEMES[current_theme] 