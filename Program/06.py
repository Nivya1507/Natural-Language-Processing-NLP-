import random
from collections import defaultdict

text = "I love natural language processing and I love python programming"

# Tokenize
words = text.split()

# Create bigram dictionary
bigrams = defaultdict(list)

for i in range(len(words) - 1):
    bigrams[words[i]].append(words[i + 1])

# Generate text
current_word = random.choice(words)
generated_text = [current_word]

for _ in range(10):
    next_words = bigrams.get(current_word)
    if not next_words:
        break
    next_word = random.choice(next_words)
    generated_text.append(next_word)
    current_word = next_word

print("Generated Text:")
print(" ".join(generated_text))
