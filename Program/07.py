import nltk
from nltk.tokenize import word_tokenize
from nltk import pos_tag

sentence = "NLP is an interesting subject"
tokens = word_tokenize(sentence)
tagged = pos_tag(tokens)

print("Tokens:", tokens)
print("POS Tags:", tagged)
