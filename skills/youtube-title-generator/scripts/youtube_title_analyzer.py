#!/usr/bin/env python3
"""
YouTube Title Performance Analyzer -> Auto-Generates a Personalized SKILL.md.
Input CSV columns: title, views
Splits Top 10% winning titles vs Bottom 90% failing formulas and packages a ready-to-import SKILL.md.
"""

import argparse
import csv
import math
import re
from pathlib import Path


def analyze_patterns(titles):
    avg_len = round(sum(len(t) for t in titles) / max(1, len(titles)), 1)
    has_num = sum(1 for t in titles if re.search(r"\d", t))
    has_brackets = sum(1 for t in titles if re.search(r"[\(\[\|:]", t))
    return {
        "avg_chars": avg_len,
        "pct_with_numbers": round(100 * has_num / max(1, len(titles)), 1),
        "pct_with_separators": round(100 * has_brackets / max(1, len(titles)), 1),
    }


def main():
    p = argparse.ArgumentParser(description="Build a personalized youtube-titles SKILL.md from CSV data.")
    p.add_argument("csv_file", type=Path, help="CSV with 'title' and 'views' columns")
    p.add_argument("-o", "--output", type=Path, default=Path("youtube-titles-SKILL.md"), help="Output SKILL.md path")
    args = p.parse_args()

    rows = []
    with open(args.csv_file, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            title = (r.get("title") or r.get("Title") or "").strip()
            views_s = (r.get("views") or r.get("Views") or "0").replace(",", "").strip()
            if title:
                rows.append({"title": title, "views": int(float(views_s or 0))})

    if not rows:
        raise SystemExit("No valid title rows found in CSV.")

    rows.sort(key=lambda x: x["views"], reverse=True)
    top_n = max(1, math.ceil(len(rows) * 0.10))
    winners = rows[:top_n]
    losers = rows[top_n:]
    w_stats = analyze_patterns([r["title"] for r in winners])

    out = [
        "---",
        "name: youtube-titles-personalized",
        "description: Generates high-CTR YouTube titles trained on this channel's Top 10% winning titles and Bottom 90% failing formulas.",
        "---",
        "",
        "# Personalized YouTube Title Generator Skill",
        "",
        f"## Winning Title Benchmarks (Top {top_n} of {len(rows)} videos)",
        f"- Average character length: **{w_stats['avg_chars']} chars**",
        f"- Titles containing numbers: **{w_stats['pct_with_numbers']}%**",
        f"- Titles using brackets/colons/pipes: **{w_stats['pct_with_separators']}%**",
        "",
        "## TOP 10% WINNING PATTERNS (Model These)",
    ]
    for r in winners:
        out.append(f"- **[{r['views']:,} views]** {r['title']}")

    out += ["", "## BOTTOM 90% FAILING FORMULAS (Avoid These)"]
    for r in losers[:25]:
        out.append(f"- [{r['views']:,} views] {r['title']}")

    out += [
        "",
        "## Instructions When Invoked",
        "1. Research the requested topic on the web if it is a new tool or release.",
        "2. Generate 10 ranked title ideas modeled on the Top 10% patterns above.",
        "3. List 3 specific title angles to AVOID for this topic.",
        "4. Suggest 3 high-potential adjacent video ideas.",
        "",
    ]

    args.output.write_text("\n".join(out), encoding="utf-8")
    print(f"Generated personalized SKILL.md from {len(rows)} videos -> {args.output}")


if __name__ == "__main__":
    main()
