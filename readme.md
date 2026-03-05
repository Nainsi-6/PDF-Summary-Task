# PDF Summary Task

A Python-based tool that reads a PDF file, extracts its text content, analyzes word frequency, and outputs structured statistics as a JSON file.

---

## Quick Start

```bash
# Step 1 — Activate the virtual environment (Windows PowerShell)
env\Scripts\Activate.ps1

# After activation your terminal prompt will look like:
# (env) PS C:\Users\...\PDF-Summary-Task>

# Step 2 — Run the solution
python solution/solution.py

# Expected output:
# PDF summary created successfully!

# Step 3 — Run all tests
pytest -v

# Expected output:
# collected 6 items
# 6 passed
```

---

## Overview

This project processes `document.pdf` and generates a structured summary of its textual content. The program reads the PDF, extracts all text, analyzes word frequency statistics, and writes the results to `summary.json`.

The generated output includes:

- **Total words** — the full word count of the document
- **Unique words** — the count of distinct words used
- **Top 5 most frequent words** — ranked by occurrence, with counts

The task simulates a real-world document processing pipeline: reading unstructured data, extracting meaningful statistics, and persisting results in a clean, machine-readable format.

---

## Project Structure

```
PDF-SUMMARY-TASK/
│
├── instruction.md              # Task prompt description for the agent
├── task.toml                   # Task metadata and configuration
├── document.pdf                # Input PDF file to be processed
├── summary.json                # Output file generated at runtime
│
├── environment/
│   └── Dockerfile              # Docker environment setup for isolated execution
│
├── solution/
│   ├── solution.py             # Core Python implementation of the pipeline
│   └── solve.sh                # Shell script that invokes the solution
│
└── tests/
    ├── test.sh                 # Shell-based test runner
    └── test_pdf_summary.py     # Pytest test suite (6 test cases)
```

---

## How It Works

The solution runs the following steps sequentially:

### Step 1 — Read the PDF

Opens `document.pdf` from the project root using a Python PDF processing library.

### Step 2 — Extract Text

Pulls all raw text content from every page in the document and combines it into a single string.

### Step 3 — Clean and Tokenize

Processes the raw text into individual word tokens. Handles whitespace normalization, punctuation stripping, and case normalization so that words are counted consistently.

### Step 4 — Count Total Words

Counts all word tokens in the cleaned, tokenized text to produce the `total_words` value.

### Step 5 — Count Unique Words

Identifies how many distinct words appear in the document to produce the `unique_words` value.

### Step 6 — Find Top 5 Words

Ranks all words by frequency in descending order and selects the top 5 most common, along with their occurrence count.

### Step 7 — Write Output

Serializes all statistics into `summary.json` and saves it to the project root. Existing files are overwritten on each run.

---

## Output Format

The generated `summary.json` follows this structure:

```json
{
  "total_words": 43,
  "unique_words": 31,
  "top_5_words": [
    {
      "word": "customer",
      "count": 4
    },
    {
      "word": "feedback",
      "count": 4
    },
    {
      "word": "product",
      "count": 3
    },
    {
      "word": "quality",
      "count": 2
    },
    {
      "word": "service",
      "count": 2
    }
  ]
}
```

### Field Reference

| Field | Type | Description |
|-------|------|-------------|
| `total_words` | `integer` | Total number of word tokens in the document |
| `unique_words` | `integer` | Number of distinct words found |
| `top_5_words` | `array` | Ordered list of the 5 most frequent words |
| `top_5_words[].word` | `string` | The word |
| `top_5_words[].count` | `integer` | Number of times it appears in the document |

---

## Running Tests

The project includes **6 automated tests** that verify end-to-end correctness of the pipeline output.

```bash
pytest -v
```

### Test Coverage

| # | Test | What It Verifies |
|---|------|-----------------|
| 1 | File creation | `summary.json` exists after the solution runs |
| 2 | Required fields | JSON contains `total_words`, `unique_words`, `top_5_words` |
| 3 | Word count validity | `total_words` is a positive integer |
| 4 | Top 5 format | Each entry has both `word` (string) and `count` (integer) fields |
| 5 | Unique vs total | `unique_words` ≤ `total_words` |
| 6 | Valid JSON | Output file is parseable, well-formed JSON |

All 6 tests must pass before the task is considered complete.

---

## Environment Setup

The project uses a pre-configured virtual environment. All required packages are already installed — no manual dependency installation is needed.

### Activate on Windows (PowerShell)

```bash
env\Scripts\Activate.ps1
```

### Activate on Mac / Linux

```bash
source env/bin/activate
```

### Requirements

- Python `3.x`
- `pytest`
- PDF processing library (e.g. `PyPDF2` or `pdfplumber` — referenced in `solution.py`)

> Do not install packages globally. Always work within the activated `env` environment.

---

## Docker Support

A `Dockerfile` is included under `environment/` for fully isolated execution:

```bash
# Build the image
docker build -t pdf-summary-task ./environment

# Run the solution inside the container
docker run --rm -v $(pwd):/app pdf-summary-task python solution/solution.py
```

---

## Notes

- PDF parsing warnings may appear in the terminal depending on the internal structure of the input file. These do not affect output correctness and can be safely ignored.
- `summary.json` is generated at runtime and will be overwritten on each run.
- The virtual environment is pre-configured — do not modify it unless necessary.
- The task is designed to mirror real-world document extraction scenarios: reading unstructured input, computing statistics, and persisting results in a structured format.

---

**Author:** Nainsi Gupta — PDF Summary Task
