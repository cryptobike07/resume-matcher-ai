# Resume Matcher AI

A Python-based foundation for an AI-powered resume and job matching system. This project currently provides a deterministic synthetic dataset generator and automated tests.

## Project Structure

```text
resume-matcher-ai/
├── data/
│   └── synthetic/
│       ├── candidates.jsonl
│       ├── jobs.jsonl
│       └── applications.jsonl
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── taxonomy/
│       ├── ranking/
│       ├── safety/
│       └── api/
├── tests/
│   └── test_data_gen.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Requirements

- Python 3.12
- pip

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/cryptobike07/resume-matcher-ai.git
cd resume-matcher-ai
```

Create and activate a virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Generate the Synthetic Dataset

Run:

```bash
python -m src.matcher.data_gen
```

The generator uses a fixed default random seed of `42` to produce reproducible data.

Expected output:

- 300 candidate records
- 60 job records
- 1,200 application outcome records

Generated datasets are saved as JSON Lines (`.jsonl`) files in `data/synthetic/`.

## Run Tests

Execute:

```bash
python -m pytest tests/test_data_gen.py -v
```

The tests verify deterministic generation, record counts, schemas, timestamp coverage, and reproducible JSONL output.

## Dataset Overview

| Dataset | Records | Description |
|---|---:|---|
| Candidates | 300 | Candidate profiles, cities, experience, raw skills, and resume text |
| Jobs | 60 | Job titles, required skills, preferred skills, and creation timestamps |
| Applications | 1,200 | Candidate-job applications, application timestamps, and shortlist outcomes |

The synthetic data includes inconsistent skill casing, aliases, sparse skill profiles, and entry-level candidates to support future data normalization and matching experiments.

## Configuration

Use `.env.example` as a reference for local environment configuration. Do not commit real credentials or secrets.

## Project Status

Module 1, Week 1: Repository bootstrap and synthetic dataset generation.
