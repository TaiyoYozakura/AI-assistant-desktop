VOICE_SETTINGS = {
    'voice': 'default',
    'rate': 200,
    'volume': 1.0
}
def set_voice(voice):
    VOICE_SETTINGS['voice'] = voice
def set_rate(rate):
    VOICE_SETTINGS['rate'] = rate
def set_volume(volume):
    VOICE_SETTINGS['volume'] = volume
def get_settings():
    return VOICE_SETTINGS 