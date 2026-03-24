from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "Artificial intelligence is the future",
    "Machine learning is a part of AI",
    "I love programming and artificial intelligence"
]

query = ["artificial intelligence"]

vectorizer = TfidfVectorizer()

matrix = vectorizer.fit_transform(documents + query)

similarity = (matrix[-1] @ matrix[:-1].T).toarray()

for i, score in enumerate(similarity[0]):
    print("Document", i+1, "Similarity:", score)
