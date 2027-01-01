# Hostel Mess Feedback Analyzer

[![CI](https://github.com/akifomar/hostel-mess-feedback-analyzer/actions/workflows/ci.yml/badge.svg)](https://github.com/akifomar/hostel-mess-feedback-analyzer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)

A menu-driven Python CLI application built for **Computational Thinking and Programming (`2026CSAE100`)** to record, validate, store, and analyze hostel mess meal feedback.

## Features

- Add meal feedback with strict date (`YYYY-MM-DD`), meal (`Breakfast`/`Lunch`/`Dinner`), and rating (`1–5`) validation
- Persistent CSV storage (`feedback.csv`, created automatically on first run) with optional `--csv` override
- Look up average ratings per dish (case-insensitive)
- Rank dishes deterministically by average rating, rating count, and dish name, flagging low-rated dishes (below `3.0/5`)
- Count predefined complaint keywords (`cold`, `oily`, `stale`) using whole-word matching
- Generate a 7-day rolling weekly feedback summary

## Project structure

```text
hostel-mess-feedback-analyzer/
├── .github/workflows/
│   └── ci.yml
├── hostel_mess_feedback_analyzer.py
├── feedback_sample.csv
├── tests/
│   └── test_analyzer.py
├── LICENSE
├── .gitignore
└── README.md
```

## Quick start

Requires **Python 3.10+** (standard library only — no external packages).

```bash
python3 hostel_mess_feedback_analyzer.py
```

To try the app directly with the included sample data:

```bash
python3 hostel_mess_feedback_analyzer.py --csv feedback_sample.csv
```

Note: the weekly summary shows entries from the latest 7 calendar days.

## Running tests

```bash
python3 -m unittest discover -s tests -v
```

## Menu options

1. Add feedback
2. Dish average
3. Rank dishes and show low-rated dishes
4. Generate weekly summary
5. Exit
