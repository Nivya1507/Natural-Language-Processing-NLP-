from collections import defaultdict, Counter

# Training data (word, tag)
training_data = [
    ("I", "PRP"),
    ("love", "VBP"),
    ("NLP", "NNP"),
    ("love", "VBP"),
    ("python", "NN"),
    ("python", "NN"),
    ("is", "VBZ"),
    ("fun", "JJ")
]

# Build probability model
model = defaultdict(list)

for word, tag in training_data:
    model[word].append(tag)

# Convert to most frequent tag
prob_model = {}
for word, tags in model.items():
    prob_model[word] = Counter(tags).most_common(1)[0][0]

# Test sentence
sentence = "I love python"
words = sentence.split()

print("POS Tagging Output:")
for word in words:
    tag = prob_model.get(word, "NN")  # Default tag NN
    print((word, tag))
