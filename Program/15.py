import nltk

grammar = nltk.PCFG.fromstring("""
S -> NP VP [1.0]
NP -> 'she' [1.0]
VP -> 'eats' [1.0]
""")

parser = nltk.ViterbiParser(grammar)

sentence = "she eats".split()

for tree in parser.parse(sentence):
    print(tree)
