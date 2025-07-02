import random
JOKES = [
    "Why did the computer go to the doctor? Because it had a virus!",
    "I'm not lazy, I'm just on energy-saving mode.",
    "Why do programmers prefer dark mode? Because light attracts bugs!"
]
QUOTES = [
    "The best way to predict the future is to invent it.",
    "Life is short. Build stuff that matters.",
    "Hello, I am Jarvis. At your service."
]
def tell_joke():
    return random.choice(JOKES)
def random_quote():
    return random.choice(QUOTES) 