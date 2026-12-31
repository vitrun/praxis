#!/usr/bin/env python3
"""Count opportunities and resolved outcomes per pattern in an annotated CSV."""

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

COMMON = (
    "unscreened",
    "absent",
    "unknown_input",
    "unknown_visibility",
    "hidden",
    "pending",
    "uncertain",
)
OUTCOMES = {"eval": ("fail", "pass"), "train": ("demonstrated", "weak", "conflict")}


def count_patterns(stream, stage, expected=None):
    reader = csv.reader(stream, strict=True)
    header = [s.strip() for s in next(reader, [])]
    if len(header) < 2 or header[0] != "unit" or not all(header):
        raise ValueError("expected unit followed by at least one named pattern")
    if len(set(header)) != len(header):
        raise ValueError("duplicate CSV column")
    outcomes = OUTCOMES[stage]
    counts = {name: Counter(dict.fromkeys(COMMON + outcomes, 0)) for name in header[1:]}
    units = set()
    for row in reader:
        if len(row) != len(header):
            raise ValueError(f"line {reader.line_num}: wrong column count")
        unit = row[0].strip()
        if not unit or unit in units:
            raise ValueError(f"line {reader.line_num}: missing or duplicate unit")
        units.add(unit)
        for col, (pattern, raw) in enumerate(zip(counts, row[1:]), 2):
            status = raw.strip() or "unscreened"
            if status not in counts[pattern]:
                raise ValueError(f"line {reader.line_num}, column {col}: invalid {stage} status")
            counts[pattern][status] += 1

    if not units:
        raise ValueError("no units supplied")
    if expected is not None and len(units) != expected:
        raise ValueError(f"expected {expected} units, got {len(units)}")

    patterns = {}
    for name, c in counts.items():
        resolved = sum(c[s] for s in outcomes)
        visible = resolved + c["uncertain"] + c["pending"]
        patterns[name] = {
            "counts": c,
            "source_opportunities": visible + c["hidden"] + c["unknown_visibility"],
            "visible_opportunities": visible,
            "resolved": resolved,
            f"{outcomes[0]}_rate_among_resolved": c[outcomes[0]] / resolved if resolved else None,
        }
    return {"stage": stage, "units": len(units), "patterns": patterns}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--stage", choices=OUTCOMES, required=True)
    cli.add_argument("--expected", type=int, help="expected number of units")
    cli.add_argument("csv", help="UTF-8 CSV file or - for standard input")
    args = cli.parse_args()
    try:
        if args.csv == "-":
            sys.stdin.reconfigure(encoding="utf-8-sig", errors="strict", newline="")
            report = count_patterns(sys.stdin, args.stage, args.expected)
        else:
            with Path(args.csv).open(encoding="utf-8-sig", newline="") as stream:
                report = count_patterns(stream, args.stage, args.expected)
    except (ValueError, OSError, csv.Error) as exc:
        cli.error(str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
