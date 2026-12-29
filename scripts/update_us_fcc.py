#!/usr/bin/env python3
"""Build the US list from the FCC's public Unwanted Calls complaint data.

Only numbers with at least THRESHOLD complaints in the rolling 12-month window
are included. The FCC does not verify these complaints and caller ID can be
spoofed, so the list deliberately uses a repeat-complaint threshold.

Source: https://opendata.fcc.gov/Consumer/Consumer-Complaints-Data-Unwanted-Calls/vakf-fz8e
Licence: Public Domain U.S. Government (https://www.usa.gov/government-works)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

DATASET_URL = "https://opendata.fcc.gov/resource/vakf-fz8e.json"
CATALOG_ID = "us-fcc-unwanted-calls"
OUTPUT_PATH = Path("data/lists/us-fcc-unwanted-calls.txt")
PAGE_SIZE = 50_000


def normalize_us_number(raw: object) -> str | None:
    """Return a valid US NANP number as E.164, or None.

    Accepts 10 digits, 11 digits starting with 1, punctuation and a leading +.
    Rejects extensions, non-US numbers, reserved N11 codes and obvious
    placeholders such as 000-000-0000 and 555-555-5555.
    """
    digits = re.sub(r"[^0-9]", "", str(raw or ""))
    if len(digits) == 10:
        digits = "1" + digits
    if len(digits) != 11 or not digits.startswith("1"):
        return None

    area, exchange, line = digits[1:4], digits[4:7], digits[7:]
    if area[0] not in "23456789" or exchange[0] not in "23456789":
        return None
    if area[1:] == "11" or exchange[1:] == "11":
        return None
    if len(set(digits[1:])) == 1:
        return None
    if exchange == "555" and "0100" <= line <= "0199":
        return None
    return "+" + digits


def build_numbers(rows: list[dict], allowlist: list[str], threshold: int) -> list[str]:
    """Aggregate complaint counts after normalizing formatting variants."""
    counts: dict[str, int] = {}
    for row in rows:
        number = normalize_us_number(row.get("caller_id_number"))
        if number is None:
            continue
        try:
            complaints = int(row.get("complaints", 0))
        except (TypeError, ValueError):
            continue
        counts[number] = counts.get(number, 0) + complaints

    allow = {str(number).strip() for number in allowlist}
    return sorted(number for number, count in counts.items()
                  if count >= threshold and number not in allow)


def render_list(numbers: list[str], threshold: int) -> str:
    header = (
        "// name: United States: FCC unwanted calls\n"
        f"// description: US numbers with at least {threshold} FCC unwanted-call "
        "complaints in the last 12 months.\n"
        "// maintainer: Hashwall\n"
        "// source: https://opendata.fcc.gov/Consumer/Consumer-Complaints-Data-Unwanted-Calls/vakf-fz8e\n"
        "// license: Public Domain U.S. Government "
        "(https://www.usa.gov/government-works)\n"
    )
    return header + "".join(f"{number}\n" for number in numbers)


def fetch_complaint_groups(start: datetime, end: datetime) -> list[dict]:
    """Fetch non-empty caller-ID groups from the FCC's Socrata API."""
    rows: list[dict] = []
    offset = 0
    where = (
        f"issue_date >= '{start:%Y-%m-%dT%H:%M:%S}' "
        f"AND issue_date < '{end:%Y-%m-%dT%H:%M:%S}' "
        "AND caller_id_number IS NOT NULL AND caller_id_number != ''"
    )
    while True:
        query = urllib.parse.urlencode({
            "$select": "caller_id_number, count(*) AS complaints",
            "$where": where,
            "$group": "caller_id_number",
            "$order": "caller_id_number",
            "$limit": str(PAGE_SIZE),
            "$offset": str(offset),
        })
        with urllib.request.urlopen(f"{DATASET_URL}?{query}", timeout=120) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError("FCC API returned an unexpected response")
        rows.extend(batch)
        if len(batch) < PAGE_SIZE:
            return rows
        offset += len(batch)


def update_catalog_count(path: Path, count: int, write: bool) -> bool:
    """Update approxNumbers for the FCC entry. Return whether it changed."""
    catalog = json.loads(path.read_text(encoding="utf-8"))
    for entry in catalog.get("lists", []):
        if entry.get("id") == CATALOG_ID:
            if entry.get("approxNumbers") == count:
                return False
            entry["approxNumbers"] = count
            if write:
                path.write_text(
                    json.dumps(catalog, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8",
                )
            return True
    raise ValueError(f"catalog entry {CATALOG_ID!r} not found")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Update the US list from FCC complaints.")
    parser.add_argument("--root", default=".", help="Project root (contains data/).")
    parser.add_argument("--threshold", type=int, default=3,
                        help="Minimum complaints in the rolling window (default: 3).")
    parser.add_argument("--days", type=int, default=365,
                        help="Rolling window in days (default: 365).")
    parser.add_argument("--check", action="store_true",
                        help="Exit non-zero if the list or catalog would change.")
    args = parser.parse_args(argv)
    if args.threshold < 1 or args.days < 1:
        parser.error("--threshold and --days must be positive")

    root = Path(args.root).resolve()
    output_path = root / OUTPUT_PATH
    catalog_path = root / "data/catalog.json"
    allowlist = json.loads(
        (root / "data/allowlist.json").read_text(encoding="utf-8")
    ).get("numbers", [])

    end = datetime.now(timezone.utc).replace(microsecond=0) + timedelta(days=1)
    start = end - timedelta(days=args.days)
    rows = fetch_complaint_groups(start, end)
    numbers = build_numbers(rows, allowlist, args.threshold)
    rendered = render_list(numbers, args.threshold)
    current = output_path.read_text(encoding="utf-8") if output_path.exists() else ""
    list_changed = rendered != current
    catalog_changed = update_catalog_count(catalog_path, len(numbers), write=False)

    if args.check:
        changed = list_changed or catalog_changed
        print(f"{'CHANGED' if changed else 'unchanged'}: {len(numbers)} US number(s)")
        return 1 if changed else 0

    if list_changed:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered, encoding="utf-8")
        print(f"wrote {len(numbers)} number(s) to {output_path}")
    else:
        print(f"unchanged: {len(numbers)} US number(s); list left as is")

    update_catalog_count(catalog_path, len(numbers), write=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
