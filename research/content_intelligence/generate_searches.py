#!/usr/bin/env python3
"""Materialise BT38's original 100,000 search expressions without network calls."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ["Search ID", "Platform", "Batch", "BT38 category", "Intent", "Search query"]

def build():
    m = json.loads((ROOT / "search_library.json").read_text(encoding="utf-8"))
    groups = {p: [] for p in m["platforms"]}
    for category, subjects in m["topics"].items():
        for subject, subject_offset in subjects.items():
            for context, context_offset in m["contexts"].items():
                for intent, rule in m["intents"].items():
                    p = m["platforms"][(subject_offset + context_offset + rule["offset"]) % len(groups)]
                    query = rule["template"].format(t=subject, c=context)
                    groups[p].append((category, intent, query))
    rows = []
    for platform, group in groups.items():
        # Stable mixed ordering; different from the original spreadsheet IDs.
        group.sort(key=lambda r: (hashlib.sha256(r[2].encode()).hexdigest(), r))
        for position, (category, intent, query) in enumerate(group):
            rows.append((f"CI{len(rows)+1:06d}", platform, position//100+1, category, intent, query))
    verify(rows, m["canonical_sha256"])
    return rows

def verify(rows, expected_digest):
    if len(rows) != 100000 or len({r[0] for r in rows}) != 100000 or len({r[5] for r in rows}) != 100000:
        raise ValueError("Row, ID or unique-query count mismatch")
    platform_counts = Counter(r[1] for r in rows)
    if len(platform_counts) != 10 or set(platform_counts.values()) != {10000}:
        raise ValueError("Platform count mismatch")
    canonical = "\n".join(sorted("\t".join((r[1], r[3], r[4], r[5])) for r in rows))
    actual = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    if actual != expected_digest:
        raise ValueError(f"Original corpus fingerprint mismatch: {actual}")
    return actual

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--platform")
    parser.add_argument("--batch", type=int, choices=range(1, 101))
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    rows = build()
    if args.platform:
        if args.platform not in {r[1] for r in rows}:
            parser.error("Unknown platform")
        rows = [r for r in rows if r[1] == args.platform]
    if args.batch:
        rows = [r for r in rows if r[2] == args.batch]
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(FIELDS)
            w.writerows(rows)
    print(f"Full corpus verified; selected {len(rows)} rows; no searches executed.")

if __name__ == "__main__":
    main()
