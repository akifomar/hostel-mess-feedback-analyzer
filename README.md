# Hostel Mess Feedback Analyzer

A menu-driven Python CLI application built for **Computational Thinking and Programming (`2026CSAE100`)** to record, validate, store, and analyze hostel mess meal feedback.

## Features

- Add meal feedback with strict date (`YYYY-MM-DD`) and rating (`1–5`) validation
- Persistent CSV storage (`feedback.csv`, created automatically on first run)
- Look up average ratings per dish (case-insensitive)
- Rank dishes by average rating and flag low-rated dishes (below `3.0/5`)
- Count predefined complaint keywords (`cold`, `oily`, `stale`) using whole-word matching
- Generate a 7-day rolling weekly feedback summary

## Project structure

```text
hostel-mess-feedback-analyzer/
├── hostel_mess_feedback_analyzer.py
├── feedback_sample.csv
├── .gitignore
└── README.md
```

## Quick start

Requires **Python 3.10+** (standard library only — no external packages).

```bash
python3 hostel_mess_feedback_analyzer.py
```

To try the app with the included demo rows, copy `feedback_sample.csv` to `feedback.csv` first (note the weekly summary shows entries from the latest 7 calendar days).

## Menu options

1. Add feedback
2. Dish average
3. Rank dishes and show low-rated dishes
4. Generate weekly summary
5. Exit
