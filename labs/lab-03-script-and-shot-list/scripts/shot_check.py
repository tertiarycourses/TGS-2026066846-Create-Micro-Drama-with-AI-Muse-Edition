#!/usr/bin/env python3
"""Usage: python3 scripts/shot_check.py outputs/shot-list.csv
Checks a vertical shot list against the seven coverage rules in the lab sheet."""
import csv, re, sys
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")) if (r.get("start_sec") or "").strip()]
def f(r, k):
    try: return float(r[k])
    except (ValueError, KeyError, TypeError): return None
lens = [(f(r, "end_sec") or 0) - (f(r, "start_sec") or 0) for r in rows]
total = sum(lens); cov = [(r.get("coverage") or "").strip().lower() for r in rows]
TEXT = re.compile(r"notice|sign\b|readable|typed|title card|end card|phone screen|waveform|caption", re.I)
MULTI = re.compile(r"\band then\b|\bthen\b|;", re.I)
two = re.compile(r"\btwo-shot\b|\bboth\b|\btogether\b", re.I)
checks = [
 ("6 to 8 shots, total 55 to 65 seconds", 6 <= len(rows) <= 8 and 55 <= total <= 65),
 ("shot 1 is 3 seconds or less", bool(lens) and 0 < lens[0] <= 3),
 ("no shot is longer than 10 seconds", bool(lens) and all(0 < x <= 10 for x in lens)),
 ("each shot has one action and one character", all((r.get("action") or "").strip() and not MULTI.search(r["action"]) and not two.search((r.get("subject") or "") + " " + r["action"]) for r in rows)),
 ("readable text is coverage = editor", all(c == "editor" for r, c in zip(rows, cov) if TEXT.search((r.get("subject") or "") + " " + (r.get("action") or "")))),
 ("at least one shot is imply or editor", any(c in ("imply", "editor") for c in cov) and all(c in ("generate", "imply", "editor") for c in cov)),
 ("shots run in order with no gaps", all(abs((f(b, "start_sec") or 0) - (f(a, "end_sec") or 0)) < 0.01 for a, b in zip(rows, rows[1:]))),
]
bad = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name); bad += not ok
print(f"shots: {len(rows)}   total: {total:.0f}s   generate: {cov.count('generate')}   imply: {cov.count('imply')}   editor: {cov.count('editor')}")
print("RESULT: SHOT LIST OK" if not bad else f"RESULT: {bad} RULE(S) TO FIX")
