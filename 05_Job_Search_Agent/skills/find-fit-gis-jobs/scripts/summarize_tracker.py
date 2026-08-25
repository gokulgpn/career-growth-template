#!/usr/bin/env python3
"""Summarize application history for duplicate-safe job searching."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path


ACTIVE = {
    "sent",
    "awaiting response",
    "interview",
    "screening",
    "assessment",
    "offer",
    "follow-up",
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("tracker", type=Path)
    args = parser.parse_args()

    with args.tracker.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    statuses = Counter((row.get("Status") or "Unknown").strip() for row in rows)
    employers = Counter((row.get("Company") or "Unknown").strip() for row in rows)
    active = [
        row
        for row in rows
        if (row.get("Status") or "").strip().casefold() in ACTIVE
    ]

    print(f"Applications: {len(rows)}")
    print("Statuses: " + ", ".join(f"{key}={value}" for key, value in statuses.most_common()))
    print("\nActive or pending:")
    for row in sorted(active, key=lambda item: item.get("Date Added", ""), reverse=True):
        print(
            f"- {row.get('Company', '')} | {row.get('Role', '')} | "
            f"{row.get('Status', '')} | {row.get('Date Added', '')}"
        )

    repeated = [(name, count) for name, count in employers.most_common() if count > 1]
    print("\nEmployers with multiple records:")
    for name, count in repeated:
        print(f"- {name}: {count}")


if __name__ == "__main__":
    main()
