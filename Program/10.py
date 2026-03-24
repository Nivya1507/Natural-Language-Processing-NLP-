def transformation_based_tagger(sentence):
    words = sentence.split()
    
    # Step 1: Initial tagging (baseline)
    tags = ['NN'] * len(words)

    # Step 2: Apply transformation rules
    for i, word in enumerate(words):
        w = word.lower()

        # Rule 1: Determiners
        if w in ['the', 'a', 'an']:
            tags[i] = 'DT'

        # Rule 2: Word ends with 'ing'
        elif w.endswith('ing'):
            tags[i] = 'VBG'

        # Rule 3: Word ends with 'ly'
        elif w.endswith('ly'):
            tags[i] = 'RB'

        # Rule 4: After "to" → Verb
        elif i > 0 and words[i-1].lower() == 'to':
            tags[i] = 'VB'

    return list(zip(words, tags))


# Example
sentence = "The boy likes to play happily in the garden"
result = transformation_based_tagger(sentence)

for word, tag in result:
    print(f"{word} -> {tag}")
