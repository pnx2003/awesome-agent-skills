#!/usr/bin/env python3
"""Validate and query the Agent RSI paper catalog using only the standard library."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path


CATALOG = Path(__file__).resolve().parents[1] / "references" / "paper-catalog.csv"
REQUIRED = [
    "slug",
    "year",
    "title",
    "kind",
    "tier",
    "mutable_object",
    "timing",
    "persistence",
    "feedback",
    "rsi_level",
    "paper_url",
    "code_url",
    "code_checked",
    "notes",
]
KINDS = {"foundation", "method", "benchmark", "survey", "audit", "safety", "adjacent"}
TIERS = {"classic", "core", "representative", "adjacent"}
CODE_VALUES = {"yes", "no", "n-a"}


def load_catalog(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != REQUIRED:
            raise ValueError(f"unexpected columns: {reader.fieldnames}; expected: {REQUIRED}")
        return list(reader)


def validate(rows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for line, row in enumerate(rows, start=2):
        slug = row["slug"].strip()
        if not slug:
            errors.append(f"line {line}: empty slug")
        elif slug in seen:
            errors.append(f"line {line}: duplicate slug {slug}")
        seen.add(slug)
        try:
            year = int(row["year"])
            if year < 1950 or year > 2100:
                errors.append(f"line {line}: implausible year {year}")
        except ValueError:
            errors.append(f"line {line}: invalid year {row['year']!r}")
        try:
            level = int(row["rsi_level"])
            if level not in range(6):
                errors.append(f"line {line}: rsi_level must be 0..5")
        except ValueError:
            errors.append(f"line {line}: invalid rsi_level {row['rsi_level']!r}")
        if row["kind"] not in KINDS:
            errors.append(f"line {line}: unknown kind {row['kind']!r}")
        if row["tier"] not in TIERS:
            errors.append(f"line {line}: unknown tier {row['tier']!r}")
        if row["code_checked"] not in CODE_VALUES:
            errors.append(f"line {line}: code_checked must be yes, no, or n-a")
        for column in ("paper_url", "code_url"):
            value = row[column].strip()
            if value and not value.startswith("https://"):
                errors.append(f"line {line}: {column} must be blank or https URL")
    return errors


def matches(row: dict[str, str], args: argparse.Namespace) -> bool:
    haystack = " ".join(row.values()).casefold()
    if args.query and args.query.casefold() not in haystack:
        return False
    if args.tier and row["tier"] != args.tier:
        return False
    if args.kind and row["kind"] != args.kind:
        return False
    if args.object and args.object.casefold() not in row["mutable_object"].casefold():
        return False
    if args.min_rsi is not None and int(row["rsi_level"]) < args.min_rsi:
        return False
    if args.code == "yes" and not row["code_url"]:
        return False
    if args.code == "no" and row["code_url"]:
        return False
    if args.year_from is not None and int(row["year"]) < args.year_from:
        return False
    if args.year_to is not None and int(row["year"]) > args.year_to:
        return False
    return True


def print_table(rows: list[dict[str, str]]) -> None:
    columns = ["year", "rsi_level", "tier", "mutable_object", "title", "code_url"]
    labels = {"year": "Year", "rsi_level": "L", "tier": "Tier", "mutable_object": "Object", "title": "Title", "code_url": "Code"}
    widths = {}
    for column in columns:
        widths[column] = min(52, max(len(labels[column]), *(len(r[column]) for r in rows)) if rows else len(labels[column]))

    def clipped(value: str, width: int) -> str:
        return value if len(value) <= width else value[: width - 1] + "…"

    print("  ".join(labels[c].ljust(widths[c]) for c in columns))
    print("  ".join("-" * widths[c] for c in columns))
    for row in rows:
        values = []
        for column in columns:
            value = "yes" if column == "code_url" and row[column] else ("no" if column == "code_url" else row[column])
            values.append(clipped(value, widths[column]).ljust(widths[column]))
        print("  ".join(values))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=CATALOG)
    parser.add_argument("--validate", action="store_true")
    parser.add_argument("--query")
    parser.add_argument("--tier", choices=sorted(TIERS))
    parser.add_argument("--kind", choices=sorted(KINDS))
    parser.add_argument("--object", help="substring match on mutable_object")
    parser.add_argument("--min-rsi", type=int, choices=range(6))
    parser.add_argument("--code", choices=["any", "yes", "no"], default="any")
    parser.add_argument("--year-from", type=int)
    parser.add_argument("--year-to", type=int)
    parser.add_argument("--format", choices=["table", "json", "csv"], default="table")
    args = parser.parse_args()

    try:
        rows = load_catalog(args.catalog)
    except (OSError, ValueError) as exc:
        print(f"catalog error: {exc}", file=sys.stderr)
        return 2

    errors = validate(rows)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if args.validate:
        print(f"OK: {len(rows)} catalog entries")
        if not any(
            (
                args.query,
                args.tier,
                args.kind,
                args.object,
                args.min_rsi is not None,
                args.code != "any",
                args.year_from is not None,
                args.year_to is not None,
            )
        ):
            return 0

    selected = [row for row in rows if matches(row, args)]
    selected.sort(key=lambda row: (-int(row["year"]), row["title"].casefold()))

    if args.format == "json":
        print(json.dumps(selected, ensure_ascii=False, indent=2))
    elif args.format == "csv":
        writer = csv.DictWriter(sys.stdout, fieldnames=REQUIRED, lineterminator="\n")
        writer.writeheader()
        writer.writerows(selected)
    else:
        print_table(selected)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
