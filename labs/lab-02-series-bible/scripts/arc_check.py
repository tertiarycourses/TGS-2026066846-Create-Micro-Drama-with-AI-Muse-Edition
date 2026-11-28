#!/usr/bin/env python3
"""Usage: python3 scripts/arc_check.py outputs/series-bible.csv
Checks a series bible: logline, three characters (want, obstacle, flaw) and a six-episode arc."""
import csv, sys
rows = [r for r in csv.reader(open(sys.argv[1], encoding="utf-8-sig")) if r and not r[0].startswith("#")]
rows = [(r + [""] * 8)[:8] for r in rows[1:]]
log = [r for r in rows if r[0].strip() == "logline"]; ch = [r for r in rows if r[0].strip() == "character"]
ep = sorted([r for r in rows if r[0].strip() == "episode"], key=lambda r: r[1])
FAKE = ("dream", "prank", "joke", "it was nothing", "just kidding", "imagined")
def stakes():
    try: return [int(r[6]) for r in ep]
    except ValueError: return []
st = stakes(); cliffs = [r[5].strip().lower() for r in ep]
checks = [
 ("logline present, 35 words or fewer", bool(log) and 0 < len(log[0][2].split()) <= 35),
 ("three characters, each with want, obstacle and flaw", len(ch) >= 3 and all(r[2].strip() and r[3].strip() and r[4].strip() and r[5].strip() for r in ch)),
 ("exactly six episodes", len(ep) == 6),
 ("every episode has a hook, a turn and a cliffhanger", bool(ep) and all(r[3].strip() and r[4].strip() and r[5].strip() for r in ep)),
 ("stakes are 1 to 5 and never fall", len(st) == len(ep) and bool(st) and all(1 <= s <= 5 for s in st) and all(b >= a for a, b in zip(st, st[1:]))),
 ("no cliffhanger repeats an earlier one", len(set(cliffs)) == len(cliffs) and all(cliffs)),
 ("no cliffhanger is a fake-out", not any(w in c for c in cliffs for w in FAKE)),
 ("every episode leaves an open question", bool(ep) and all(r[7].strip().endswith("?") for r in ep)),
]
bad = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name); bad += not ok
print("RESULT: ARC OK" if not bad else f"RESULT: {bad} RULE(S) TO FIX")
