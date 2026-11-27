"""README -> clean DataFrame.  Single source of truth for the parsing rules used by the CLI, tests and notebook."""
from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

ENTRY = re.compile(
    r"^\s*[\*\-]\s+\[(?P<title>[^\]]+)\]\((?P<url>[^)]*)\)\s*(?:[-–—:]+\s*(?P<desc>.*))?$"
)
FIRST_SECTION = "Accommodation"
COLUMNS = ["industry", "subsection", "title", "url", "description"]


def parse_readme(text: str) -> pd.DataFrame:
    """Return one row per project entry with its industry and sub-section (raw, uncleaned)."""
    rows, industry, sub, started = [], None, None, False
    for line in text.splitlines():
        if line.startswith("## "):
            industry, sub = line[3:].strip(), None
            started = started or industry.startswith(FIRST_SECTION)
            continue
        if not started:
            continue
        if line.startswith("#### "):
            sub = line[5:].strip()
            continue
        m = ENTRY.match(line)
        if m and industry:
            rows.append({"industry": industry, "subsection": sub, **m.groupdict()})
    return pd.DataFrame(rows, columns=["industry", "subsection", "title", "url", "desc"]).rename(
        columns={"desc": "description"}
    )


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    """Whitespace, http-only links, de-duplicated URLs, engineered features."""
    df = raw.copy()
    df["title"] = df["title"].str.strip().str.replace(r"\s+", " ", regex=True)
    df["url"] = df["url"].str.strip()
    df["description"] = df["description"].fillna("").str.strip()
    df = df[df["url"].str.startswith("http")].drop_duplicates(subset="url").reset_index(drop=True)
    df["subsection"] = df["subsection"].fillna("General")
    df["domain"] = df["url"].str.extract(r"https?://(?:www\.)?([^/]+)")[0].str.lower()
    df["is_github"] = df["domain"].eq("github.com")
    df["desc_words"] = df["description"].str.split().str.len().fillna(0).astype(int)
    df["has_desc"] = df["desc_words"] > 0
    return df


def load(path: str | Path = "CATALOGUE.md") -> pd.DataFrame:
    return clean(parse_readme(Path(path).read_text(encoding="utf-8")))
