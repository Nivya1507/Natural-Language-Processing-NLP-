import nltk

grammar = nltk.CFG.fromstring("""
S -> NP VP
NP -> 'he'
VP -> 'runs'
""")

parser = nltk.ChartParser(grammar)

sentence = "he runs".split()

trees = list(parser.parse(sentence))

if trees:
    print("Sentence follows agreement")
else:
    print("Sentence does not follow agreement")
