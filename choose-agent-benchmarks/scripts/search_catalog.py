#!/usr/bin/env python3
"""Filter the compact Agent Benchmark Atlas catalog.

Examples:
  python search_catalog.py --domain web --maturity canonical
  python search_catalog.py --needs vm --interaction dynamic
  python search_catalog.py --query "research judge"
  python search_catalog.py --list-values
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


CATALOG = Path(__file__).resolve().parents[1] / "references" / "catalog.json"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domain", action="append", help="Domain filter; repeat for OR")
    parser.add_argument("--maturity", action="append", help="Maturity filter; repeat for OR")
    parser.add_argument("--type", dest="benchmark_type", action="append", help="Type filter")
    parser.add_argument("--interaction", action="append", help="static, dynamic, live, or async")
    parser.add_argument("--needs", action="append", help="Required dependency tag; repeats are AND")
    parser.add_argument("--max-resource", choices=["R1", "R2", "R3", "R4", "R5", "R6"])
    parser.add_argument("--query", help="Case-insensitive free-text query")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of a table")
    parser.add_argument("--list-values", action="store_true", help="List available filter values")
    return parser.parse_args()


def load_catalog() -> dict[str, Any]:
    with CATALOG.open(encoding="utf-8") as handle:
        return json.load(handle)


def normalized(values: list[str] | None) -> set[str]:
    return {value.casefold() for value in values or []}


def resource_ceiling(resource: str) -> int:
    values = [int(part[1:]) for part in resource.split("-") if part.startswith("R")]
    return max(values) if values else 99


def matches(item: dict[str, Any], args: argparse.Namespace) -> bool:
    for key, requested in (
        ("domain", args.domain),
        ("maturity", args.maturity),
        ("type", args.benchmark_type),
        ("interaction", args.interaction),
    ):
        if requested and item[key].casefold() not in normalized(requested):
            return False
    needed = normalized(args.needs)
    if needed and not needed.issubset(normalized(item.get("needs"))):
        return False
    if args.max_resource and resource_ceiling(item["resource"]) > int(args.max_resource[1:]):
        return False
    if args.query:
        haystack = " ".join(
            [item["name"], item["domain"], item["maturity"], item["type"],
             item["interaction"], item["resource"], *item.get("needs", [])]
        ).casefold()
        if all(term not in haystack for term in args.query.casefold().split()):
            return False
    return True


def list_values(items: list[dict[str, Any]]) -> None:
    for key in ("domain", "maturity", "type", "interaction", "resource"):
        values = sorted({item[key] for item in items}, key=str.casefold)
        print(f"{key}: {', '.join(values)}")
    needs = sorted({need for item in items for need in item.get("needs", [])})
    print(f"needs: {', '.join(needs)}")


def print_table(items: list[dict[str, Any]]) -> None:
    columns = ("name", "domain", "maturity", "interaction", "resource", "reference")
    widths = {column: len(column) for column in columns}
    for item in items:
        for column in columns:
            widths[column] = max(widths[column], len(str(item[column])))
    header = "  ".join(column.ljust(widths[column]) for column in columns)
    print(header)
    print("  ".join("-" * widths[column] for column in columns))
    for item in items:
        print("  ".join(str(item[column]).ljust(widths[column]) for column in columns))
    print(f"\n{len(items)} benchmark(s)")


def main() -> None:
    args = parse_args()
    data = load_catalog()
    items = data["benchmarks"]
    if args.list_values:
        list_values(items)
        return
    selected = [item for item in items if matches(item, args)]
    selected.sort(key=lambda item: (item["domain"].casefold(), item["name"].casefold()))
    if args.json:
        print(json.dumps(selected, ensure_ascii=False, indent=2))
    else:
        print_table(selected)


if __name__ == "__main__":
    main()
