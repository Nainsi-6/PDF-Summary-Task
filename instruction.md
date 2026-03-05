## Task: Extract and Summarize PDF Content

You have been given a PDF file named `document.pdf` that contains customer feedback from a survey.

Your task is to:

1. Read the PDF file using Python
2. Extract all text content from the PDF
3. Count the number of words in the document
4. Count the number of unique words (case-insensitive)
5. Find the top 5 most frequent words (excluding common words like "the", "a", "and", "is", "to")
6. Save the results to a JSON file named `summary.json` with the following format:

```json
{
  "total_words": 150,
  "unique_words": 95,
  "top_5_words": [
    {"word": "feedback", "count": 12},
    {"word": "product", "count": 10},
    {"word": "quality", "count": 8},
    {"word": "service", "count": 7},
    {"word": "customer", "count": 6}
  ]
}
```

The PDF will be provided in the working directory. Your solution must handle PDF files with multiple pages and various text layouts.
