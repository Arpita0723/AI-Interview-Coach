import re

def clean_text(text):
    """
    Remove special characters and extra spaces
    """
    text = re.sub(r'\s+',' ',text)
    text = re.sub(r'[^a-zA-Z0-9., ]', '' , text)
    return text.strips()
