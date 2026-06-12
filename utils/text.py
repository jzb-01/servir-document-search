import unicodedata

# ----------------------------
# NORMALIZE PDF TEXT CONTENT
# ----------------------------

def normalize_text(text):
    text = text.lower()
    text = unicodedata.normalize('NFD', text)
    text = "".join(char for char in text if unicodedata.category(char) != 'Mn')
    return text