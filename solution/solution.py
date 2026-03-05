import json
from collections import Counter
from pypdf import PdfReader

# Common words to exclude
STOP_WORDS = {
    "the", "a", "and", "is", "to", "in", "for", "of", "with", "on",
    "at", "by", "this", "that", "as", "be", "an", "or", "are", "was",
    "been", "it", "can", "but", "from", "will", "have", "has", "had",
    "do", "does", "did", "its", "my", "your", "our", "their", "what"
}

# Read PDF
pdf = PdfReader("document.pdf")
full_text = ""

for page in pdf.pages:
    text = page.extract_text()
    if text:
        full_text += text

# Convert to lowercase and split into words
words = full_text.lower().split()

# Remove non-alphabetic characters and filter
cleaned_words = []
for word in words:
    # Keep only alphabetic content
    clean_word = ''.join(c for c in word if c.isalpha())
    if clean_word and clean_word not in STOP_WORDS:
        cleaned_words.append(clean_word)

# Count words
total_words = len(cleaned_words)
unique_words = len(set(cleaned_words))

# Find top 5 most frequent words
word_counts = Counter(cleaned_words)
top_5 = word_counts.most_common(5)

# Format output
result = {
    "total_words": total_words,
    "unique_words": unique_words,
    "top_5_words": [
        {"word": word, "count": count}
        for word, count in top_5
    ]
}

# Save to JSON
with open("summary.json", "w") as f:
    json.dump(result, f, indent=2)

print("PDF summary created successfully!")
print(json.dumps(result, indent=2))
