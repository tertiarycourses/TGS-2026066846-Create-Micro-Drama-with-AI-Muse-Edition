#!/usr/bin/env python3
"""Usage: python3 scripts/edit_check.py outputs/edit-decision-list.csv
Checks an edit decision list: length, pace, cut reasons, one continuity fix, caption, sound and export settings."""
import csv, re, sys
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")) if (r.get("shot") or "").strip()]
meta = {r["shot"].split(":", 1)[1].strip(): (r.get("reason_for_the_cut") or "").strip().lower() for r in rows if r["shot"].startswith("META:")}
cuts = [r for r in rows if not r["shot"].startswith("META:") and (r.get("in_sec") or "").strip()]
def f(v):
    try: return float(v)
    except (ValueError, TypeError): return None
lens = [(f(r["out_sec"]) or 0) - (f(r["in_sec"]) or 0) for r in cuts]; total = sum(lens)
def n(k):
    m = re.search(r"-?\d+(\.\d+)?", meta.get(k, "")); return float(m.group()) if m else None
checks = [
 ("total length is 55 to 65 seconds", 55 <= total <= 65),
 ("the hook shot is 3 seconds or less", bool(lens) and 0 < lens[0] <= 3),
 ("no shot is longer than 10 seconds; average under 8", bool(lens) and max(lens) <= 10 and total / len(lens) < 8),
 ("every cut has a reason", all((r.get("reason_for_the_cut") or "").strip() for r in cuts)),
 ("at least one continuity fix is logged", any((r.get("continuity_fix") or "").strip() for r in cuts)),
 ("captions are inside the safe zone", meta.get("captions_in_safe_zone", "").startswith("y")),
 ("dialogue peaks near -6 dB; music 12 to 18 dB below", n("dialogue_peak_db") is not None and -9 <= n("dialogue_peak_db") <= -3 and n("music_below_dialogue_db") is not None and 12 <= n("music_below_dialogue_db") <= 18),
 ("export is 1080x1920 MP4", "1080x1920" in meta.get("export", "").replace(" x ", "x") and "mp4" in meta.get("export", "")),
]
bad = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name); bad += not ok
if lens: print(f"shots: {len(lens)}   total: {total:.0f}s   average shot: {total / len(lens):.1f}s   longest: {max(lens):.0f}s")
print("RESULT: EDIT OK" if not bad else f"RESULT: {bad} RULE(S) TO FIX")
