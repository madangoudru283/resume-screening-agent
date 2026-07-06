# PROJECT REPORT: AI-POWERED RESUME SCREENING AGENT

## 1. Project Overview
The **Resume Screening Agent** is a modular, high-performance command-line utility built in Python to solve a core recruitment challenge: sorting and ranking candidate profiles against job requirements. Built with advanced text extraction, regex heuristics, and semantic search models, the agent extracts contact details, educations, and skills from raw PDF resumes and calculates a **hybrid fit score** against a given job description (JD). 

---

## 2. Architecture & Modules
The application is structured following modern software engineering patterns, keeping parsers, scoring algorithms, metadata extractors, and main coordinators isolated:

```
resume-screening-agent/
├── app.py                      # Main coordinator & dashboard console CLI
├── requirements.txt            # Package dependencies
├── .env                        # Local configurations (weights, folder paths)
├── .env.example                # Configuration template
├── job_description/
│   └── jd.txt                  # The active Job Description file
├── resumes/
│   └── *.pdf                   # Candidate resume database
├── output/
│   ├── ranking.csv             # Structured rankings report (CSV format)
│   └── ranking.json            # Full detailed metadata extract (JSON format)
└── utils/
    ├── __init__.py
    ├── parser.py               # Raw PDF text extractor (PyPDF2 wrapper)
    ├── extractor.py            # Regex heuristic metadata & skills matching engines
    └── scorer.py               # TF-IDF Cosine Similarity & hybrid score logic
```

### Module Descriptions:
- **`utils/parser.py`**: Interacts with the filesystem and `PyPDF2` to read candidate PDFs. It cleans up potential page translation/loading exceptions, returning a normalized text string.
- **`utils/extractor.py`**: Implements regex engines to identify:
  - **Emails & Phones**: Clean, global matches mapping standard international and national numbers.
  - **Candidate Name**: Capitalized word length boundaries, filtering out common header categories.
  - **Education**: Section-bound parsing that locates the `EDUCATION` block and parses subsequent lines, with strict action-verb filters to prevent false positives (e.g. mistaking "prompt engineering" work items for an engineering degree).
  - **Skills**: Vocabulary boundary checks matching against a curated technical skill dictionary (30+ skills).
- **`utils/scorer.py`**: Computes mathematical TF-IDF Cosine Similarity vector models and matches skill intersection ratios.
- **`app.py`**: Orchestrates data loading, passes models, outputs structured CSV/JSON results, and draws an ASCII-safe console dashboard.

---

## 3. Workflow & Processing Pipeline
The agent operates in a sequential ETL (Extract, Transform, Load) pipeline:

```mermaid
graph TD
    A[Start: Load jd.txt] --> B[Parse JD & Extract Target Skills]
    B --> C[Scan resumes/ Directory for PDFs]
    C --> D[Parse PDF Text via PyPDF2]
    D --> E[Extract Contact info, Education, and Skills]
    E --> F[Calculate TF-IDF Cosine Similarity]
    F --> G[Calculate Skill Intersection Ratio]
    G --> H[Combine into Weighted Hybrid Score]
    H --> I[Generate Top 3 Alignment Reasons]
    I --> J[Rank Candidates & Write to CSV/JSON]
    J --> K[Print ASCII CLI Report Dashboard]
    K --> L[End]
```

---

## 4. Mathematical Scoring Model
The system replaces single-metric semantic models with a **Hybrid scoring engine** combining semantic alignment with explicit credential matching:

$$\text{Match Score} = (w_{\text{tfidf}} \times \text{TF-IDF Cosine Similarity}) + (w_{\text{skills}} \times \text{Skills Intersection Score})$$

### Components:
1. **TF-IDF Cosine Similarity** ($S_{\text{tfidf}}$):
   - Computes term frequencies and inverse document frequencies across the resume pool and Job Description.
   - Measures the cosine angle between vectors, capturing broad contextual and semantic overlaps.
2. **Skills Intersection Score** ($S_{\text{skills}}$):
   
   $$S_{\text{skills}} = \frac{|\text{Skills}_{\text{Resume}} \cap \text{Skills}_{\text{JD}}|}{|\text{Skills}_{\text{JD}}|}$$
   
   - Measures exact matches against required technical skill keys.
3. **Weights** ($w_{\text{tfidf}}, w_{\text{skills}}$):
   - Configurable in `.env`. The default weights are $0.4$ for TF-IDF and $0.6$ for Skills. This prioritizes candidates who actually hold the specific technical skills required, while allowing semantic text overlap to act as a secondary filter.

---

## 5. Challenges Faced & Solutions
1. **Windows Encoding Violations (`charmap` errors)**:
   - *Problem*: Windows shells default to `cp1252` encoding. Emojis and bullet points (e.g. `\u25e6` / `\x7f`) crashed standard `print()` statements.
   - *Solution*: Replaced non-ASCII block-drawing items and emojis in console summaries with high-readability standard ASCII alternative markers (`|-`, `*`, `[STATUS]`).
2. **Education False Positives**:
   - *Problem*: Scanning for the word "Engineering" matched lines like "optimized prompt engineering workflows" as a degree.
   - *Solution*: Upgraded `extract_education()` to look for `EDUCATION` section headers first, parsing the lines immediately below. Added action-verb filters (e.g. *developed, built, optimized*) to discard workflow accomplishments.
3. **Phone Number Truncation**:
   - *Problem*: Standard US/Indian numbers like `+91-9353457670` matched only the first 7 digits due to restrictive regex groups.
   - *Solution*: Refactored regex patterns to capture global 10-digit formats, supporting country codes separated by spaces, dots, or hyphens.

---

## 6. Future Improvements
- **LLM Integration**: Supplement the regex parser with localized LLM inference (e.g., using Ollama or API-based Anthropic/OpenAI integrations) to perform high-fidelity semantic summaries and structured schema parsing.
- **Dynamic Skill Vocabulary**: Dynamically build the technical vocabulary dictionary by parsing the Job Description with named entity recognition (NER) rather than relying on a predefined skill list.
- **Web Frontend**: Wrap the agent in a lightweight `Streamlit` or `Flet` dashboard to allow interactive drag-and-drop resume uploading and rank sorting.
