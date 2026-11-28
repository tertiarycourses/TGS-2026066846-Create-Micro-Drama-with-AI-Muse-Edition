#!/usr/bin/env python3
"""Usage: python3 scripts/retention_report.py data/analytics-ep1-3.csv
Prints, for each episode: viewed vs swiped away (second 3), completion rate, engagement rate and the two steepest 6-second drops.
Reads analytics-summary.csv from the same folder for views, likes, comments, shares and follows."""
import csv, os, sys
from collections import defaultdict
path = sys.argv[1]; curve = defaultdict(dict)
for r in csv.DictReader(open(path, encoding="utf-8-sig")):
    curve[int(r["episode"])][int(r["second"])] = float(r["retention_pct"])
summ = {int(r["episode"]): r for r in csv.DictReader(open(os.path.join(os.path.dirname(path), "analytics-summary.csv"), encoding="utf-8-sig"))}
WIN = 6
for ep in sorted(curve):
    c = curve[ep]; last = max(c); s = summ[ep]; views = int(s["views"])
    eng = (int(s["likes"]) + int(s["comments"]) + int(s["shares"])) / views * 100
    drops = sorted(((c[a] - c[a + WIN], a) for a in range(4, last - WIN + 1)), reverse=True)
    picked = []
    for d, a in drops:                       # two steepest windows that do not overlap
        if all(abs(a - b) >= WIN for _, b in picked): picked.append((d, a))
        if len(picked) == 2: break
    print(f"Episode {ep}  ({last}s, {views:,} views)")
    print(f"  viewed vs swiped away (second 3): {c[3]:.0f}%")
    print(f"  completion rate:                  {c[last]:.0f}%")
    print(f"  engagement rate:                  {eng:.1f}%     follow rate: {int(s['follows']) / views * 100:.1f}%")
    for d, a in picked:
        print(f"  drop: second {a} to second {a + WIN}, minus {d:.1f} points")
print("RESULT: REPORT DONE. Now match each drop to data/beat-sheets-ep1-3.csv.")
