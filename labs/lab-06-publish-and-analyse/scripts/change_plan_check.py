#!/usr/bin/env python3
"""Usage: python3 scripts/change_plan_check.py outputs/change-plan.csv
Checks a Change Plan: one structural, one scripting and one editing change, each tied to evidence and a target metric."""
import csv, re, sys
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")) if (r.get("kind") or "").strip()]
kinds = sorted(r["kind"].strip().upper() for r in rows)
VAGUE = ("more engaging", "better", "improve the", "more interesting", "optimise", "optimize")
def g(r, k): return (r.get(k) or "").strip()
checks = [
 ("three rows: STRUCTURE, SCRIPT and EDIT", kinds == ["EDIT", "SCRIPT", "STRUCTURE"]),
 ("each finding states a number", all(re.search(r"\d", g(r, "finding")) for r in rows) and bool(rows)),
 ("each evidence names the episode and the seconds", all(re.search(r"ep(isode)?\.?\s*\d", g(r, "evidence"), re.I) and re.search(r"second", g(r, "evidence"), re.I) for r in rows) and bool(rows)),
 ("each cause names what was on screen", all(len(g(r, "cause").split()) >= 5 for r in rows) and bool(rows)),
 ("each change is specific enough for an editor", all(len(g(r, "change_for_episode_4").split()) >= 8 and not any(v in g(r, "change_for_episode_4").lower() for v in VAGUE) for r in rows) and bool(rows)),
 ("each change has a target metric with a number", all(re.search(r"\d", g(r, "how_we_will_know")) for r in rows) and bool(rows)),
]
bad = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name); bad += not ok
print("RESULT: CHANGE PLAN OK" if not bad else f"RESULT: {bad} RULE(S) TO FIX")
