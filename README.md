# Resume Screening Agent

A modular and professional Python-based screening tool designed to automate candidate resume ranking. The agent extracts text from PDF resumes, calculates semantic matching scores against a given job description using TF-IDF and Cosine Similarity, and exports structured reports in both CSV and JSON formats.

Designed as an assessment project for a **Junior AI Research Associate** role.

---

## Features

- **Automated Text Extraction**: Recursively parses PDF resumes page-by-page using `PyPDF2`.
- **Heuristic Metadata Extraction**: Parses contact details (Email and Phone Number) and infers candidate names from resume layout or filenames.
- **Advanced Text Preprocessing**: Cleans raw text (lowercasing, punctuation removal, whitespace management) to optimize NLP accuracy.
- **Vector Space Matching**: Vectorizes document content using Term Frequency-Inverse Document Frequency (TF-IDF) with English stop words filtering.
- **Cosine Similarity Scoring**: Measures the cosine angle between resume vectors and the job description vector to yield an objective match score.
- **Dual Export Options**: Automatically saves ranked results in `output/ranking.csv` and `output/ranking.json` for easy dashboard or database ingestion.
- **Interactive CLI Report**: Prints a clean summary table directly in the terminal upon execution.

---

## Directory Structure

```text
resume-screening-agent/
├── app.py                  # Main orchestration script
├── generate_test_data.py   # Test dataset generator (resumes and reportlab setup)
├── requirements.txt        # Project dependencies
├── .env                    # Active environment configurations
├── .env.example            # Environment configurations template
├── resumes/                # Directory containing PDF resumes to screen
├── job_description/        # Directory containing job descriptions
│   └── jd.txt              # The reference job description text file
├── output/                 # Destination folder for ranking exports
│   ├── ranking.csv         # Ranked candidates table in CSV format
│   └── ranking.json        # Ranked candidates metadata in structured JSON
└── utils/                  # Utility helper package
    ├── __init__.py
    ├── parser.py           # Handles PDF read operations using PyPDF2
    ├── extractor.py        # Performs text cleaning and contact regex extraction
    └── scorer.py           # Computes TF-IDF vectors and Cosine Similarity
```

---

## Setup and Installation

### Prerequisites
- Python 3.8 or higher.
- `pip` package manager.

### Step 1: Clone or Navigate to the Directory
Ensure you are in the root directory of the project:
```bash
cd resume-screening-agent
```

### Step 2: Set Up Virtual Environment (Recommended)
Create and activate a virtual environment to manage dependencies cleanly:
```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
Install all required modules from `requirements.txt`:
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables
Copy `.env.example` to `.env` (or let the app use defaults):
```bash
cp .env.example .env
```

---

## Usage Guide

### 1. Generating Mock Data (Quick Start)
To test the pipeline out of the box, run the included `generate_test_data.py` script. This script automatically downloads `reportlab` and compiles three PDF resumes representing different match profiles (High, Medium, and Low alignment):
```bash
python generate_test_data.py
```
This generates files inside `resumes/`:
- `alice_smith_ai_researcher.pdf` (High match - AI background)
- `bob_jones_web_developer.pdf` (Medium match - General software development)
- `charlie_brown_graphic_designer.pdf` (Low match - Fine arts and design)

*Note: A sample job description for a "Junior AI Research Associate" is already provided at `job_description/jd.txt`.*

### 2. Running the Screen Application
Run the orchestrator script to rank the candidate profiles:
```bash
python app.py
```

### 3. Reviewing Results
Once execution completes, you will see a summary table printed in the terminal:
```text
                      SCREENING SUMMARY TABLE
===============================================================================
Rank  | Candidate Name       | Email                        | Match Score (%)
-------------------------------------------------------------------------------
1     | Alice Smith          | alice.smith@example.com      | 46.12          %
2     | Bob Jones            | bob.jones@example.com        | 10.9           %
3     | Charlie Brown        | charlie.b@example.com        | 3.86           %
===============================================================================
```

Detailed exports will be written to the `output/` directory:
- **`output/ranking.csv`**: Suitable for opening in spreadsheets.
- **`output/ranking.json`**: Suitable for programmatic integrations.

---

## Methodology & Mathematical Explanation

### TF-IDF (Term Frequency-Inverse Document Frequency)
TF-IDF calculates the relevance of words across a corpus of documents (the resumes and the job description):
- **Term Frequency (TF)**: Measures how frequently a term appears in a document.
- **Inverse Document Frequency (IDF)**: Downweights words that appear too frequently across all documents (such as "the", "and", or "is"), highlighting unique terms like "PyTorch", "TF-IDF", or "regression".

### Cosine Similarity
To score similarity, the text documents are converted into vectors in a high-dimensional word space. Cosine similarity calculates the cosine of the angle between the resume vector $\vec{A}$ and the job description vector $\vec{B}$:

$$\text{Similarity}(\vec{A}, \vec{B}) = \cos(\theta) = \frac{\vec{A} \cdot \vec{B}}{\|\vec{A}\| \|\vec{B}\|}$$

- A score of **1.0** indicates identical word distributions (perfect semantic match).
- A score of **0.0** indicates no shared keywords.
