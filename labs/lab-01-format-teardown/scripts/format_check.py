#!/usr/bin/env python3
"""Usage: python3 scripts/format_check.py outputs/format-sheet.csv
Checks a micro drama Format Sheet (field,value) against the eight rules in the lab sheet."""
import csv, re, sys
rows = {r["field"].strip(): (r.get("value") or "").strip() for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"))}
def num(k):
    m = re.search(r"\d+", rows.get(k, "")); return int(m.group()) if m else None
checks = [
 ("aspect_ratio is 9:16", rows.get("aspect_ratio", "").replace(" ", "") == "9:16"),
 ("resolution is 1080x1920", rows.get("resolution", "").replace(" ", "").lower() == "1080x1920"),
 ("episode_length_sec is 45 to 180", num("episode_length_sec") is not None and 45 <= num("episode_length_sec") <= 180),
 ("episode_count is 5 to 100", num("episode_count") is not None and 5 <= num("episode_count") <= 100),
 ("hook_deadline_sec is 3 or less", num("hook_deadline_sec") is not None and num("hook_deadline_sec") <= 3),
 ("captions are burned in, inside the safe zone", "safe zone" in rows.get("caption_style", "").lower() and "burn" in rows.get("caption_style", "").lower()),
 ("release_cadence names a pattern and a time", bool(re.search(r"\d", rows.get("release_cadence", ""))) and len(rows.get("release_cadence", "").split()) >= 3),
 ("every row has a value", all(v for v in rows.values()) and len(rows) >= 11),
]
bad = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name); bad += not ok
print("RESULT: FORMAT OK" if not bad else f"RESULT: {bad} RULE(S) TO FIX")
