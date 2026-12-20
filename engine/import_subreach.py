#!/usr/bin/env python3
"""Convert a pinned Subreach CSV export into BT38's local review queue."""
import argparse
import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

REQUIRED = {"post_id", "subreddit", "url", "title", "draft"}
MAX_BYTES = 10 * 1024 * 1024

def import_export(source, queue, now):
    if queue.get("version") != 1 or not isinstance(queue.get("items"), list):
        raise ValueError("Invalid BT38 queue format")
    keys = {entry["id"] for entry in queue["items"]}
    reader = csv.DictReader(source, strict=True)
    columns = reader.fieldnames or []
    if len(columns) != len(set(columns)) or not REQUIRED.issubset(columns):
        raise ValueError("Invalid Subreach export header")
    added = duplicates = skipped = 0
    for row in reader:
        if None in row or any(row.get(k) is None for k in REQUIRED):
            skipped += 1
            continue
        post_id = row["post_id"].strip().lower().removeprefix("t3_")
        subreddit, title, draft = (row[k].strip() for k in ("subreddit", "title", "draft"))
        try:
            url = urlsplit(row["url"].strip())
        except ValueError:
            skipped += 1
            continue
        match = re.match(r"^/r/([a-z0-9_]+)/comments/([a-z0-9]+)(?:/|$)", url.path, re.I)
        if not (url.scheme == "https" and url.netloc.lower() in {"reddit.com", "www.reddit.com", "old.reddit.com"}
                and match and match.group(1).lower() == subreddit.lower()
                and match.group(2).lower() == post_id and 1 <= len(post_id) <= 32
                and 0 < len(title) <= 500 and 0 < len(draft) <= 10000):
            skipped += 1
            continue
        key = "reddit:" + post_id
        if key in keys:
            duplicates += 1
            continue
        keys.add(key)
        queue["items"].append({
            "id": key, "platform": "reddit", "source": "subreach",
            "thread_url": f"https://www.reddit.com/r/{subreddit}/comments/{post_id}/",
            "title": title, "proposed_reply": draft, "imported_at": now,
            "source_published_at": None, "status": "pending_review",
            "approved_at": None, "delivery_status": "not_sent",
        })
        added += 1
    return {"added": added, "duplicates": duplicates, "skipped": skipped,
            "total": len(queue["items"]), "external_actions": 0}

def checked(path):
    if path.stat().st_size > MAX_BYTES:
        raise ValueError("Input is over 10 MiB")
    return path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("export", type=Path)
    p.add_argument("output", type=Path, help="New queue file; never overwrites")
    p.add_argument("--existing", type=Path, help="Optional prior BT38 queue")
    args = p.parse_args()
    try:
        queue = json.loads(checked(args.existing).read_text(encoding="utf-8")) if args.existing else {"version": 1, "items": []}
        with checked(args.export).open(encoding="utf-8-sig", newline="") as f:
            report = import_export(f, queue, datetime.now(timezone.utc).isoformat())
        encoded = json.dumps(queue, ensure_ascii=False, indent=2) + "\n"
        with args.output.open("x", encoding="utf-8") as f:
            f.write(encoded)
        print(json.dumps(report))
    except (OSError, ValueError, AttributeError, KeyError, TypeError, csv.Error) as exc:
        p.exit(1, f"Import failed: {exc}\n")

if __name__ == "__main__":
    main()
