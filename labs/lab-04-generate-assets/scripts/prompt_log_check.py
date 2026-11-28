#!/usr/bin/env python3
"""Usage: python3 scripts/prompt_log_check.py outputs/prompt-log.csv
Checks a Prompt Log: five-part video prompts, one change per refinement, one accepted version, disclosure row."""
import csv, sys
from collections import defaultdict
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")) if (r.get("shot") or "").strip()]
disc = [r for r in rows if r["shot"].strip().upper() == "DISCLOSURE"]
work = [r for r in rows if r["shot"].strip().upper() != "DISCLOSURE" and (r.get("prompt") or "").strip()]
video = [r for r in work if "video" in (r.get("tool") or "").lower()]
PARTS = ("SHOT TYPE", "SUBJECT", "ACTION", "LIGHTING", "STYLE")
by = defaultdict(list)
for r in work: by[r["shot"].strip()].append(r)
refined = [s for s, rs in by.items() if len(rs) >= 2]
checks = [
 ("a character sheet and at least 3 video shots are logged", any("char" in s.lower() or ("sheet" in s.lower() and any("character" in (r.get("prompt") or "").lower() for r in rs)) for s, rs in by.items()) and len({r["shot"] for r in video}) >= 3),
 ("every video prompt names shot type, subject, action, lighting and style", bool(video) and all(all(p in r["prompt"].upper() for p in PARTS) for r in video)),
 ("every video prompt asks for vertical 9:16", bool(video) and all("9:16" in r["prompt"] for r in video)),
 ("at least one shot has two or more versions", bool(refined)),
 ("every later version records the ONE change made", all((r.get("change_made") or "").strip() for rs in by.values() for r in rs[1:])),
 ("every result is judged against the script", all((r.get("result_vs_script") or "").strip() for r in work)),
 ("each shot has exactly one accepted version", all(sum((r.get("accepted") or "").strip().lower() == "yes" for r in rs) == 1 for rs in by.values())),
 ("the disclosure row is filled in", bool(disc) and "label" in (disc[0].get("prompt") or "").lower()),
]
bad = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name); bad += not ok
print(f"assets logged: {len(by)}   prompts: {len(work)}   refined shots: {len(refined)}")
print("RESULT: PROMPT LOG OK" if not bad else f"RESULT: {bad} RULE(S) TO FIX")
