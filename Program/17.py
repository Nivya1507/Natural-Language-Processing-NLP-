from nltk.corpus import wordnet

word = "bank"

synsets = wordnet.synsets(word)

for s in synsets[:3]:
    print("Synset:", s.name())
    print("Meaning:", s.definition())
    print()
