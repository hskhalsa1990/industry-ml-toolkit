"""Data-quality report with explicit pass/fail checks (a lightweight data contract)."""
from __future__ import annotations

import hashlib
from pathlib import Path

import pandas as pd

import iml_parser as parser

MIN_ROWS = 400
MIN_INDUSTRIES = 10
MAX_MISSING_DESC = 0.10


def report(readme: str | Path = "CATALOGUE.md") -> dict:
    path = Path(readme)
    raw = parser.parse_readme(path.read_text(encoding="utf-8"))
    df = parser.clean(raw)
    checks = {
        "enough_rows": len(df) >= MIN_ROWS,
        "enough_industries": df["industry"].nunique() >= MIN_INDUSTRIES,
        "urls_unique": bool(df["url"].is_unique),
        "urls_http": bool(df["url"].str.startswith("http").all()),
        "titles_non_empty": bool((df["title"].str.len() > 0).all()),
        "missing_description_ok": bool((~df["has_desc"]).mean() <= MAX_MISSING_DESC),
    }
    return {
        "readme_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "rows_raw": int(len(raw)),
        "rows_clean": int(len(df)),
        "duplicates_removed": int(len(raw) - len(parser.clean(raw)) - int((~raw["url"].str.strip().str.startswith("http")).sum())),
        "industries": int(df["industry"].nunique()),
        "github_share": round(float(df["is_github"].mean()), 4),
        "missing_description_share": round(float((~df["has_desc"]).mean()), 4),
        "checks": checks,
        "passed": all(checks.values()),
    }
