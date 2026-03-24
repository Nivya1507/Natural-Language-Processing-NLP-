from sklearn.feature_extraction.text import TfidfVectorizer

sentences = [
    "AI is transforming technology",
    "Machine learning improves AI systems"
]

vectorizer = TfidfVectorizer()

matrix = vectorizer.fit_transform(sentences)

score = (matrix[0] @ matrix[1].T).toarray()

print("Coherence score:", score)
