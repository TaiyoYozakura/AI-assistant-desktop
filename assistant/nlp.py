import spacy
nlp = spacy.load('en_core_web_sm')
def parse_natural_command(text):
    doc = nlp(text)
    # Placeholder: return text for now
    return text 