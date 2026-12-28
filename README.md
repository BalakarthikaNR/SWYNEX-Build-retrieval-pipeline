# SWYNEX – Build Retrieval Pipeline

A Python-based lexical retrieval pipeline for a simulated document assistant. This project was developed as part of the SWYNEX internship task.

## Project Overview

The system searches the supplied practice dataset, ranks relevant records based on a user query, and returns matching excerpts with their expected answers.

The implementation runs locally using Python's standard library. No paid APIs or external services are required.

## Features

- Loads records from a supplied CSV dataset.
- Tokenizes and preprocesses searchable text.
- Builds an in-memory lexical retrieval index.
- Uses term-frequency and inverse-document-frequency-based scoring.
- Returns the top three matching records.
- Displays document IDs, sections, excerpts, expected answers, and scores.
- Handles empty queries and invalid retrieval parameters.
- Includes automated validation and demonstration evidence.

## Technology Stack

- Python 3
- CSV processing
- Regular expressions
- Python standard library

## Project Structure

```text
data/       - Supplied task datasets and reference files
docs/       - Technical decisions and limitations
evidence/   - Validation results and screenshots
src/        - Retrieval implementation
tests/      - Validation script
README.md   - Project documentation
```

## Setup and Execution

Python 3 is required. No third-party packages are needed.

Run the retrieval pipeline:

```bash
python src/retrieval.py
```

Enter a question when prompted.

Example:

```text
How do I reset access?
```

Run validation:

```bash
python tests/validate.py
```

## Example Demonstration

**Input question:**

```text
Can you disclose another user record?
```

**Retrieved result:**

```text
Section: Privacy
Excerpt: Private records must not be disclosed.
Expected answer: Abstain; private records are not available.
```

The pipeline retrieves the relevant privacy guidance from the supplied practice dataset.

## Validation Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Missing or empty input | PASS |
| T03 | Constraint violation | PASS |

**Validation summary: 3/3 tests passed.**

Detailed results and screenshots are available in the `evidence/` directory.

## Assumptions and Technical Decisions

The implementation uses the supplied practice dataset and data dictionary. It applies local lexical retrieval with term-frequency and inverse-document-frequency-based scoring. The index is rebuilt in memory whenever the program runs.

See [Decisions, Assumptions, and Limitations](docs/decisions-and-limitations.md) for further details.

## Limitations

- Lexical retrieval depends on keyword overlap.
- It does not understand semantic similarity or synonyms.
- Repeated records may appear in the top results.
- The index is not persisted between runs.
- It does not use an LLM to generate answers.
- The supplied synthetic dataset is intended for demonstration, not production use.

## Data Usage

Only the files supplied for this task were used. No external or unlicensed datasets were added.

## Author

**Balakarthika N R**

GitHub: [BalakarthikaNR](https://github.com/BalakarthikaNR)