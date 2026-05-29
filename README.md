# LLM QA Lab

LLM QA Lab is a deterministic evaluation harness for AI customer-support assistants.

## Problem

AI support flows often look good in demos but regress when prompts change. This project creates a repeatable QA layer for required facts, forbidden claims, escalation rules, and prompt-version comparisons.

## Demo Flow

```bash
python -m llm_qa_lab.cli examples/support_cases.json --answer "I can check price and availability with a human specialist." --report report.md
```

## Architecture

- `models.py` defines evaluation cases and results.
- `evaluator.py` scores answers with deterministic rules.
- `report.py` creates Markdown reports for review.
- `cli.py` runs cases locally without requiring model credentials.

## Tech Stack

Python 3.14, standard library, unittest, JSON fixtures, and an adapter-friendly structure for future OpenAI-compatible providers.

## Local Setup

```bash
cd LLM-QA-Lab
python -m unittest discover -s tests -v
```

## What This Demonstrates

- Applied AI evaluation beyond chatbot demos
- Prompt regression thinking
- Safety-oriented support rules
- Offline testing without external credentials
- Clear reporting for technical and business review

## Roadmap

- Add provider adapters.
- Store run history in SQLite.
- Add YAML case support.
- Add score trend reports.

See also: [Portuguese README](README.pt-BR.md).
