import nltk

sentence = "The intelligent student solved the problem"

words = nltk.word_tokenize(sentence)

tags = nltk.pos_tag(words)

grammar = "NP: {<DT>?<JJ>*<NN>}"

chunk = nltk.RegexpParser(grammar)

tree = chunk.parse(tags)

print(tree)
