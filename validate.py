#!/usr/bin/env python3
"""Validate the supplied SWYNEX Task 01 practice dataset."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "practice-data.csv"
REQUIRED = ("reset", "enable", "input_a", "input_b", "expected_output")

def parse_bit(row, field):
    value = row.get(field)
    if value is None or value == "":
        raise ValueError(f"missing input: {field}")
    if value not in ("0", "1"):
        raise ValueError(f"{field} outside binary domain: {value}")
    return int(value)

def logic(reset, enable, input_a, input_b):
    return int((not reset) and enable and input_a and input_b)

def main():
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    mismatches = []
    for row in rows:
        bits = [parse_bit(row, field) for field in REQUIRED]
        expected = logic(*bits[:4])
        if expected != bits[4]:
            mismatches.append((row.get("case_id"), expected, bits[4]))
    print(f"Supplied dataset: {len(rows)} rows checked; mismatches={len(mismatches)}")
    if mismatches:
        for item in mismatches:
            print("MISMATCH", item)
        raise SystemExit(1)
    print("V01: normal valid input ->", logic(0, 1, 1, 1), "PASS")
    try:
        parse_bit({"reset": "0"}, "enable")
    except ValueError as exc:
        print(f"V02: {exc} PASS")
    else:
        raise SystemExit("V02 failed to reject missing input")
    try:
        parse_bit({"reset": "2"}, "reset")
    except ValueError as exc:
        print(f"V03: {exc} PASS")
    else:
        raise SystemExit("V03 failed to reject non-binary input")

if __name__ == "__main__":
    main()
