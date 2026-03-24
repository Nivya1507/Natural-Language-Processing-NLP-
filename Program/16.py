import spacy

nlp = spacy.load("en_core_web_sm")

text = "Barack Obama visited India in 2015"

doc = nlp(text)

for ent in doc.ents:
    print(ent.text, "-", ent.label_)
