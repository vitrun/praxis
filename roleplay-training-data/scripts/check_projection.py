#!/usr/bin/env python3
"""Summarize measured lengths and repeated request bands from a read-only JSONL stream."""

import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict
from contextlib import nullcontext
from pathlib import Path


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate_key")
    return result


def interval(value, upper):
    if (
        not isinstance(value, list)
        or len(value) != 2
        or any(type(n) is not int or n < 0 for n in value)
        or value[1] < value[0]
        or (upper == "exclusive" and value[0] == value[1])
    ):
        raise ValueError("invalid_interval")
    return tuple(value)


def parse(raw, upper):
    try:
        row = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_keys)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError("invalid_json_or_utf8") from exc
    if not isinstance(row, dict) or type(row.get("length")) is not int or row["length"] < 0:
        raise ValueError("expected_nonnegative_length")
    for key in ("group", "language"):
        if row.get(key) is not None and (not isinstance(row[key], str) or not row[key].strip()):
            raise ValueError("invalid_" + key)
    for key in ("band", "proposed_band"):
        if row.get(key) is not None:
            row[key] = interval(row[key], upper)
    return row


def summarize(rows, key, focus, upper):
    def contains(band, length):
        lo, hi = band
        return lo <= length and (length <= hi if upper == "inclusive" else length < hi)

    bands = Counter()
    outside = []
    groups = defaultdict(dict)
    actual = both = 0
    for line, row in rows.items():
        length, band = row["length"], row.get(key)
        if row.get("group") is not None:
            groups[row["group"]][line] = band
        if band is None:
            continue
        bands[band] += 1
        if not contains(band, length):
            outside.append(line)
        if focus and contains(focus, length):
            actual += 1
            both += band == focus

    # An incomplete group cannot establish that all its bands are distinct.
    repeated = [g for g in groups.values() if len(g) > 1]
    complete = [g for g in repeated if None not in g.values()]
    collisions = []
    for group in complete:
        counts = Counter(group.values())
        if len(counts) < len(group):
            collisions.append([line for line, band in group.items() if counts[band] > 1])
    result = {
        "measured_with_band": sum(bands.values()),
        "bands": {f"{lo}-{hi}": count for (lo, hi), count in bands.items()},
        "outside": len(outside),
        "outside_lines": outside[:10],
        "repeated_groups": len(repeated),
        "complete_repeated_groups": len(complete),
        "same_band_groups": len(collisions),
        "same_band_lines": collisions[:5],
    }
    if focus:
        result["focus_among_rows_with_band"] = {
            "interval": focus,
            "actual": actual,
            "requested": bands[focus],
            "both": both,
        }
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", help="UTF-8 JSONL measurements, or - for stdin")
    cli.add_argument("--unit", required=True, help="unit of the supplied measurements")
    cli.add_argument(
        "--upper",
        required=True,
        choices=("inclusive", "exclusive"),
        help="upper bound convention. Lower bounds are inclusive.",
    )
    cli.add_argument("--band", type=int, nargs=2, metavar=("LOW", "HIGH"))
    cli.add_argument("--sha256", help="expected digest of the measurement stream")
    args = cli.parse_args()
    if not args.unit.strip():
        cli.error("measurement unit is required")
    try:
        focus = interval(args.band, args.upper) if args.band else None
    except ValueError:
        cli.error("invalid focus interval")

    digest = hashlib.sha256()
    rows, errors = {}, {}
    with (
        nullcontext(sys.stdin.buffer) if args.file == "-" else Path(args.file).open("rb")
    ) as source:
        for line, raw in enumerate(source, 1):
            digest.update(raw)
            try:
                rows[line] = parse(raw, args.upper)
            except ValueError as exc:
                errors[line] = str(exc)
    lengths = [r["length"] for r in rows.values()]
    report = {
        "sha256": digest.hexdigest(),
        "unit": args.unit,
        "upper": args.upper,
        "rows": len(rows) + len(errors),
        "parsed_rows": len(rows),
        "invalid_rows": len(errors),
        "lengths": {"min": min(lengths), "max": max(lengths), "mean": sum(lengths) / len(lengths)}
        if lengths
        else None,
        "error_examples": dict(list(errors.items())[:10]),
        "language_values": Counter(r["language"] for r in rows.values() if r.get("language")),
        "grouped_rows": sum(r.get("group") is not None for r in rows.values()),
        "current": summarize(rows, "band", focus, args.upper),
    }
    if any(row.get("proposed_band") is not None for row in rows.values()):
        if any(r.get("band") is None or r.get("proposed_band") is None for r in rows.values()):
            cli.error(
                "comparison requires both bands for every parsed row, including unchanged rows"
            )
        report["changed_rows"] = sum(r["band"] != r["proposed_band"] for r in rows.values())
        report["proposed"] = summarize(rows, "proposed_band", focus, args.upper)
    if args.sha256 is not None:
        report["hash_matches"] = args.sha256.lower() == report["sha256"]
    print(json.dumps(report, indent=2, sort_keys=True))
    return int(not rows or bool(errors) or not report.get("hash_matches", True))


if __name__ == "__main__":
    sys.exit(main())
