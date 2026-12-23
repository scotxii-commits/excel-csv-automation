# Excel/CSV Automation — Data Cleaning CLI

Self-made portfolio project by Mohammed Abdelsalam. All sample data is synthetic; no client data.

## Problem
Messy spreadsheet exports waste hours: extra spaces, duplicate rows, mixed date formats, invalid emails and amounts. This tool cleans them in one repeatable step and flags rows a human should review instead of silently dropping them.

## What it does
- Trims whitespace, removes exact duplicates (case-insensitive)
- Standardises dates to ISO `YYYY-MM-DD` from 6 common formats
- Validates email format and numeric amounts, normalises amounts to 2 decimals
- Writes `cleaned.csv` plus a JSON report listing every flagged row and why

## How to run
```bash
python3 clean.py sample_input.csv -o sample_output.csv --report sample_report.json
python3 -m unittest -v
```
No external dependencies (Python 3 standard library only).

## Sample output
```
Input 6 | output 2 | duplicates 1 | flagged 3
```
`sample_output.csv` contains the 2 clean rows; the report flags the invalid email, unparseable date, and non-numeric amount.

## Limitations
- CSV input only (export Excel sheets to CSV first); `.xlsx` support is a planned extension
- Duplicate detection is exact-match after trimming, not fuzzy matching
- Date formats are a fixed list; ambiguous `01/02/2026` is read as day/month
