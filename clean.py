#!/usr/bin/env python3
"""Clean messy CSV exports: trim, dedupe, standardise dates, flag invalid rows.
Self-made portfolio project. Sample data is synthetic."""
import argparse, csv, json, re, sys
from datetime import datetime
from pathlib import Path

DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%d-%m-%Y", "%Y/%m/%d", "%d %b %Y")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def parse_date(v):
    for f in DATE_FORMATS:
        try: return datetime.strptime(v, f).date().isoformat()
        except ValueError: pass
    return None

def clean_rows(rows, date_col="date", email_col="email", amount_col="amount"):
    seen, cleaned, flagged = set(), [], []
    stats = {"input": len(rows), "duplicates_removed": 0, "flagged": 0, "output": 0}
    for i, raw in enumerate(rows, 2):
        row = {k.strip(): (v.strip() if isinstance(v, str) else v) for k, v in raw.items() if k}
        key = tuple(sorted((k, str(v).lower()) for k, v in row.items()))
        if key in seen:
            stats["duplicates_removed"] += 1; continue
        seen.add(key)
        problems = []
        if date_col in row and row[date_col]:
            d = parse_date(row[date_col])
            if d: row[date_col] = d
            else: problems.append(f"unparseable date: {row[date_col]}")
        if email_col in row and row[email_col] and not EMAIL_RE.match(row[email_col]):
            problems.append(f"invalid email: {row[email_col]}")
        if amount_col in row and row[amount_col]:
            try: row[amount_col] = f"{float(row[amount_col].replace(',', '')):.2f}"
            except ValueError: problems.append(f"invalid amount: {row[amount_col]}")
        if any(v == "" for v in row.values()): problems.append("empty field(s)")
        if problems:
            flagged.append({"line": i, "problems": problems, "row": row})
        else:
            cleaned.append(row)
    stats["flagged"] = len(flagged); stats["output"] = len(cleaned)
    return cleaned, flagged, stats

def main(argv=None):
    p = argparse.ArgumentParser(description="Clean a messy CSV file.")
    p.add_argument("input"); p.add_argument("-o", "--output", default="cleaned.csv")
    p.add_argument("--report", default="report.json")
    p.add_argument("--date-col", default="date"); p.add_argument("--email-col", default="email")
    p.add_argument("--amount-col", default="amount")
    a = p.parse_args(argv)
    with open(a.input, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f); rows = list(reader); fields = reader.fieldnames or []
    cleaned, flagged, stats = clean_rows(rows, a.date_col, a.email_col, a.amount_col)
    with open(a.output, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=[c.strip() for c in fields]); w.writeheader(); w.writerows(cleaned)
    Path(a.report).write_text(json.dumps({"stats": stats, "flagged": flagged}, indent=2), encoding="utf-8")
    print(f"Input {stats['input']} | output {stats['output']} | duplicates {stats['duplicates_removed']} | flagged {stats['flagged']}")
    return 0

if __name__ == "__main__": sys.exit(main())
