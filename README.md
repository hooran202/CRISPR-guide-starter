# CRISPR Guide Starter

A beginner-friendly Python project for simple CRISPR-Cas9 guide RNA discovery.

This project is designed for students and early-career researchers who want to start combining **biotechnology + Python + bioinformatics**.

It does **not** try to replace professional CRISPR design platforms. Instead, it helps you learn the workflow step by step:

- read a DNA sequence from FASTA
- scan for **SpCas9 PAM sites (NGG)**
- extract 20 nt guide candidates
- calculate GC%
- apply simple quality filters
- export ranked guides to CSV

## Why this project is useful

If you work in CRISPR, Python can help you automate repetitive analysis tasks. This starter project teaches the basic logic behind guide design:

1. find PAM motifs
2. create candidate guides
3. filter weak guides
4. rank the remaining guides
5. save results in a reusable format

## Project structure

```text
crispr-guide-starter/
├── README.md
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── data/
│   └── example_sequence.fa
├── examples/
│   └── example_output.csv
├── src/
│   └── crispr_starter/
│       ├── __init__.py
│       ├── cli.py
│       ├── guide_design.py
│       └── utils.py
└── tests/
    └── test_guide_design.py
```

## What the code does

### `guide_design.py`
Core CRISPR logic:
- scans sequence for `NGG`
- extracts 20 nt guides before the PAM
- calculates GC content
- checks simple sequence quality rules
- ranks guides with a small scoring system

### `utils.py`
Utility helpers:
- FASTA reading
- reverse complement
- CSV export

### `cli.py`
Command-line interface so you can run the tool from terminal.

## Installation

Create a virtual environment first.

### Windows
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### macOS / Linux
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Example run

This repository already contains a toy example sequence.

```bash
python -m crispr_starter.cli --fasta data/example_sequence.fa --output examples/example_output.csv
```

You can also choose how many top guides to save:

```bash
python -m crispr_starter.cli --fasta data/example_sequence.fa --top-n 10 --output examples/example_output.csv
```

## Output columns

The CSV file includes:
- `guide`
- `pam`
- `position`
- `strand`
- `gc_percent`
- `has_poly_t`
- `longest_homopolymer`
- `score`
- `passed_basic_filters`

## Beginner roadmap

If you are new, build this project in stages:

### Stage 1
Run the toy example and understand the output.

### Stage 2
Modify the scoring rules:
- prefer GC between 40 and 60
- penalize poly-T
- penalize long homopolymers

### Stage 3
Add reverse-strand guide search.

### Stage 4
Add annotation support:
- exon overlap
- CDS overlap
- target gene filtering

### Stage 5
Add off-target analysis using a real genome.

## How to upload this on GitHub

```bash
git init
git add .
git commit -m "Initial CRISPR starter project"
git branch -M main
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
```

## What to write in your GitHub description

You can use this:

> Beginner-friendly CRISPR-Cas9 guide RNA design project in Python for learning bioinformatics workflows.

## Future improvements

- support full human genome FASTA
- support GTF annotation files
- CDS/exon-aware ranking
- off-target search
- web app with Streamlit
- plots and report generation

## Important note

This project is for **learning and prototyping**. Any guide selected for real experiments should be validated using established tools, literature, and wet-lab controls.
