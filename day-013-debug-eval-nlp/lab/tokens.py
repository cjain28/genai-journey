sentences = [
    "Aaj kal life got so poor ki handle nahi hoti",
    "Zindagi is too tough jine ke liye",
    "You better rona nahi abhi",
]

import spacy, tiktoken
nlp = spacy.load("en_core_web_sm")
enc = tiktoken.get_encoding("cl100k_base")
for text in sentences:
    print(len(text.split()), len(nlp(text)), len(enc.encode(text)))