import re

# Define regex-based POS rules
patterns = [
    (r'.*ing$', 'VBG'),      # Gerund verbs
    (r'.*ed$', 'VBD'),       # Past tense verbs
    (r'.*es$', 'VBZ'),       # Verb 3rd person singular
    (r'.*ly$', 'RB'),        # Adverbs
    (r'.*ous$', 'JJ'),       # Adjectives
    (r'.*able$', 'JJ'),
    (r'.*ness$', 'NN'),      # Nouns
    (r'.*ment$', 'NN'),
    (r'^[0-9]+$', 'CD'),     # Numbers
    (r'.*', 'NN')            # Default noun
]

def rule_based_pos_tag(sentence):
    words = sentence.split()
    tagged = []

    for word in words:
        for pattern, tag in patterns:
            if re.match(pattern, word.lower()):
                tagged.append((word, tag))
                break

    return tagged

# Example
sentence = "The boy is playing happily in the garden"
result = rule_based_pos_tag(sentence)

for word, tag in result:
    print(f"{word} -> {tag}")
