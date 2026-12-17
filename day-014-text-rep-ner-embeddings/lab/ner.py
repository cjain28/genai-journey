sentences1 = [("Aaj not very much happy!"), ("I use to work at cotiviti"), ("My LWD was 27/11/2026")]
sentences2 = [("Aaj not very much happy!"), ("I use to work at Cotiviti"), ("My LWD was 27/11/2026")]
sentences2 = [("aaj not very much happy!"), ("I use to work at Cotiviti"), ("My LWD was 27/11/2026")]

import spacy

nlp = spacy.load("en_core_web_sm")
for text in sentences2:
        group = nlp(text)
        print([(e.text, e.label_) for e in group.ents])