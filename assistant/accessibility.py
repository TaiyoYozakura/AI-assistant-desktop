ACCESSIBILITY = {
    'high_contrast': False,
    'font_size': 12
}
def set_high_contrast(enabled):
    ACCESSIBILITY['high_contrast'] = enabled
def set_font_size(size):
    ACCESSIBILITY['font_size'] = size
def get_accessibility():
    return ACCESSIBILITY 