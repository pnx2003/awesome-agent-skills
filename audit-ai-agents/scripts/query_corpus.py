#!/usr/bin/env python3
"""Query and validate the bundled agent-audit literature corpus."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path


CORPUS = Path(__file__).resolve().parent.parent / "references" / "corpus.csv"
REQUIRED = {
    "id",
    "title",
    "date",
    "organization",
    "artifact_type",
    "stage",
    "scope",
    "access",
    "risk_tags",
    "evidence_status",
    "primary_url",
    "code_url",
    "notes",
}
DATE_RE = re.compile(r"^\d{4}(?:-\d{2})?(?:-\d{2})?$")
ALLOWED_STATUS = {
    "company-reported",
    "official",
    "peer-reviewed",
    "preprint",
    "code",
}


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = REQUIRED - fields
        if missing:
            raise ValueError(f"missing columns: {', '.join(sorted(missing))}")
        return list(reader)


def validate(rows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for line_no, row in enumerate(rows, start=2):
        rid = row["id"].strip()
        if not rid:
            errors.append(f"line {line_no}: empty id")
        elif rid in seen:
            errors.append(f"line {line_no}: duplicate id {rid}")
        seen.add(rid)
        for field in REQUIRED - {"code_url"}:
            if not row[field].strip():
                errors.append(f"line {line_no} ({rid}): empty {field}")
        if not DATE_RE.fullmatch(row["date"].strip()):
            errors.append(f"line {line_no} ({rid}): invalid date {row['date']!r}")
        for field in ("primary_url", "code_url"):
            url = row[field].strip()
            if url and not url.startswith("https://"):
                errors.append(f"line {line_no} ({rid}): {field} is not HTTPS")
        if row["evidence_status"].strip() not in ALLOWED_STATUS:
            errors.append(
                f"line {line_no} ({rid}): unknown evidence_status "
                f"{row['evidence_status']!r}"
            )
    return errors


def year(row: dict[str, str]) -> int:
    return int(row["date"][:4])


def contains(row: dict[str, str], field: str, query: str | None) -> bool:
    return not query or query.casefold() in row[field].casefold()


def filter_rows(rows: list[dict[str, str]], args: argparse.Namespace) -> list[dict[str, str]]:
    selected = []
    for row in rows:
        if not contains(row, "organization", args.org):
            continue
        if not contains(row, "risk_tags", args.risk):
            continue
        if not contains(row, "stage", args.stage):
            continue
        if not contains(row, "artifact_type", args.type):
            continue
        if args.text:
            haystack = " ".join(row.values()).casefold()
            if args.text.casefold() not in haystack:
                continue
        if args.year_from and year(row) < args.year_from:
            continue
        if args.year_to and year(row) > args.year_to:
            continue
        if args.code_only and not row["code_url"].strip():
            continue
        selected.append(row)
    return sorted(selected, key=lambda row: (row["date"], row["organization"], row["title"]), reverse=True)


def markdown(rows: list[dict[str, str]]) -> str:
    lines = [
        "| Date | Organization | Title | Stage | Risk | Evidence |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        title = row["title"].replace("|", "\\|")
        org = row["organization"].replace("|", "\\|")
        lines.append(
            f"| {row['date']} | {org} | [{title}]({row['primary_url']}) | "
            f"{row['stage']} | {row['risk_tags']} | {row['evidence_status']} |"
        )
    return "\n".join(lines)


def table(rows: list[dict[str, str]]) -> str:
    columns = ("date", "organization", "title", "evidence_status")
    caps = {"date": 10, "organization": 24, "title": 62, "evidence_status": 18}

    def cell(value: str, width: int) -> str:
        return value if len(value) <= width else value[: width - 1] + "…"

    widths = {
        name: min(caps[name], max(len(name), *(len(row[name]) for row in rows)))
        for name in columns
    } if rows else {name: len(name) for name in columns}
    header = "  ".join(name.ljust(widths[name]) for name in columns)
    rule = "  ".join("-" * widths[name] for name in columns)
    body = [
        "  ".join(cell(row[name], widths[name]).ljust(widths[name]) for name in columns)
        for row in rows
    ]
    return "\n".join([header, rule, *body])


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--corpus", type=Path, default=CORPUS, help="CSV path")
    p.add_argument("--org", help="organization substring")
    p.add_argument("--risk", help="risk tag such as R2 or R4")
    p.add_argument("--stage", help="lifecycle-stage substring")
    p.add_argument("--type", help="artifact-type substring")
    p.add_argument("--text", help="free-text substring across all fields")
    p.add_argument("--year-from", type=int)
    p.add_argument("--year-to", type=int)
    p.add_argument("--code-only", action="store_true")
    p.add_argument("--validate", action="store_true", help="validate before querying")
    p.add_argument("--format", choices=("table", "markdown", "json"), default="table")
    return p


def main() -> int:
    args = parser().parse_args()
    try:
        rows = load_rows(args.corpus)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    errors = validate(rows)
    if args.validate:
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        print(f"valid: {len(rows)} records in {args.corpus}", file=sys.stderr)
    elif errors:
        print(f"warning: corpus has {len(errors)} validation error(s); use --validate", file=sys.stderr)

    selected = filter_rows(rows, args)
    if args.format == "json":
        print(json.dumps(selected, ensure_ascii=False, indent=2))
    elif args.format == "markdown":
        print(markdown(selected))
    else:
        print(table(selected))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
