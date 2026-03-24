import nltk
from nltk.tokenize import word_tokenize
from nltk import pos_tag

sentence = "The boys are playing in the garden"
tokens = word_tokenize(sentence)
tagged = pos_tag(tokens)

print("Tokens:", tokens)
print("POS Tags:", tagged)
