"""
English to French Translator
Complete working version with SentencePiece
"""

# First, make sure you've run: pip install sentencepiece
# Then run this code:

from transformers import MarianTokenizer, MarianMTModel

print("Loading model...")
tokenizer = MarianTokenizer.from_pretrained("Helsinki-NLP/opus-mt-en-fr")
model = MarianMTModel.from_pretrained("Helsinki-NLP/opus-mt-en-fr")
print("Model loaded!\n")

def translate(text):
    inputs = tokenizer(text, return_tensors="pt")
    outputs = model.generate(**inputs)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

# Test it
english = "Hello, how are you?"
french = translate(english)
print(f"English: {english}")
print(f"French:  {french}")
