"""The series pack for the six labs: brief, templates, reference answers, mock analytics and checker scripts.
Everything is fictional and deterministic (no random numbers): Ondeh Days, The Kueh Heiress, the people and the figures.
build_labs.py writes FILES[lab code]["data"] to labs/<slug>/data/ and ["scripts"] to labs/<slug>/scripts/."""
import csv, io

NOTE = "Fictional training data: Ondeh Days, The Kueh Heiress, every person and every number are invented for this course."

def _csv(rows):
    b = io.StringIO(); csv.writer(b, lineterminator="\n").writerows(rows); return b.getvalue()

# ------------------------------------------------------------------ the brief
BRIEF = f"""SERIES BRIEF: THE KUEH HEIRESS
Client: Ondeh Days, a heritage kueh shop at Joo Chiat, Singapore (fictional)
{NOTE}

THE SHOP
Ondeh Days has sold hand-made kueh from the same shophouse since 1978. It was founded by Tan Siew Eng, "Ah Ma".
Best seller: ondeh-ondeh with gula melaka, 6 pieces for SGD 4.80. The shop has two staff and no marketing budget to speak of.

WHAT THE CLIENT WANTS
A six-episode vertical micro drama that makes people under 35 care about the shop. Not an advertisement.
Episodes of 60 to 75 seconds, released daily at 8.00 pm for six days on TikTok, Instagram Reels and YouTube Shorts.
Success after one week: Episode 1 completion rate of 35% or more, and 1,500 new followers across the three platforms.

STORY INGREDIENTS YOU MAY USE (all fictional)
- Mei Lin Tan, 27, fintech analyst, Ah Ma's granddaughter. She has not baked since she was twelve.
- A dented biscuit tin of handwritten recipe cards. One card is missing: the ondeh-ondeh.
- Vivian Lau, 52, founder of the KuehLab chain, once Ah Ma's apprentice.
- Darren Koh, 30, property agent and the landlord's son. He ate Ah Ma's kueh every week for ten years.
- The shophouse will be sold in 30 days.

BRAND RULES
1. The shop is the setting, not the hero. The product appears on screen at most twice an episode and is never described by a character.
2. No health claims and no halal claims.
3. No real people, no real brands, no real shop names other than the fictional ones above.
4. Everything is AI-generated or AI-assisted: switch on each platform's AI label when you publish.
5. Nothing is published without the client's approval.

PRODUCTION LIMITS
Three speaking characters. Two locations: the shop interior and the five-foot way outside.
Tools: Meta Muse for writing, images (Muse Image), video (Muse Video) and voice, LahLah Drama for the plan and LahLah Video for the edit (CapCut is a second choice).
"""

# ------------------------------------------------------------------ Lab 1
TEARDOWN_T = _csv([["start_sec", "end_sec", "beat", "what_we_see", "what_we_hear", "why_i_stayed_or_wanted_to_swipe"],
                   ["0", "", "hook", "", "", ""], ["", "", "setup", "", "", ""], ["", "", "turn", "", "", ""],
                   ["", "", "escalation", "", "", ""], ["", "", "cliffhanger", "", "", ""]])
FORMAT_ROWS = [("series_title", "The Kueh Heiress"), ("episode_length_sec", "60"), ("episode_count", "6"),
               ("release_cadence", "daily at 8.00 pm for six days"), ("aspect_ratio", "9:16"), ("resolution", "1080x1920"),
               ("hook_deadline_sec", "3"), ("caption_style", "burned-in captions, two lines, white on dark band, inside the safe zone"),
               ("safe_zone", "keep faces and captions clear of the top 10% and the bottom 20% of the frame"),
               ("platforms", "TikTok, Instagram Reels, YouTube Shorts"), ("ai_label", "on"),
               ("convention_i_keep", "every episode ends on an open question"),
               ("convention_i_break", "no slap scene: the conflict is a recipe, not a fight")]
FORMAT_T = _csv([["field", "value"]] + [(k, "") for k, _ in FORMAT_ROWS])
FORMAT_REF = _csv([["field", "value"]] + FORMAT_ROWS)

FORMAT_CHECK = '''#!/usr/bin/env python3
"""Usage: python3 scripts/format_check.py outputs/format-sheet.csv
Checks a micro drama Format Sheet (field,value) against the eight rules in the lab sheet."""
import csv, re, sys
rows = {r["field"].strip(): (r.get("value") or "").strip() for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"))}
def num(k):
    m = re.search(r"\\d+", rows.get(k, "")); return int(m.group()) if m else None
checks = [
 ("aspect_ratio is 9:16", rows.get("aspect_ratio", "").replace(" ", "") == "9:16"),
 ("resolution is 1080x1920", rows.get("resolution", "").replace(" ", "").lower() == "1080x1920"),
 ("episode_length_sec is 45 to 180", num("episode_length_sec") is not None and 45 <= num("episode_length_sec") <= 180),
 ("episode_count is 5 to 100", num("episode_count") is not None and 5 <= num("episode_count") <= 100),
 ("hook_deadline_sec is 3 or less", num("hook_deadline_sec") is not None and num("hook_deadline_sec") <= 3),
 ("captions are burned in, inside the safe zone", "safe zone" in rows.get("caption_style", "").lower() and "burn" in rows.get("caption_style", "").lower()),
 ("release_cadence names a pattern and a time", bool(re.search(r"\\d", rows.get("release_cadence", ""))) and len(rows.get("release_cadence", "").split()) >= 3),
 ("every row has a value", all(v for v in rows.values()) and len(rows) >= 11),
]
bad = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name); bad += not ok
print("RESULT: FORMAT OK" if not bad else f"RESULT: {bad} RULE(S) TO FIX")
'''

# ------------------------------------------------------------------ Lab 2
BIBLE_HEAD = ["part", "id", "name_or_title", "a", "b", "c", "d", "e"]
BIBLE_LEGEND = [["# part = logline: put the logline in name_or_title"],
                ["# part = character: id = lead, opponent or ally; name_or_title = name; a = want; b = obstacle; c = flaw; d = look; e = first_line"],
                ["# part = episode: id = 1 to 6; name_or_title = episode title; a = hook; b = turn; c = cliffhanger; d = stakes (1 to 5); e = open_question"]]
BIBLE_T = _csv(BIBLE_LEGEND + [BIBLE_HEAD, ["logline", "", "", "", "", "", "", ""]] +
               [["character", r, "", "", "", "", "", ""] for r in ("lead", "opponent", "ally")] +
               [["episode", str(i), "", "", "", "", "", ""] for i in range(1, 7)])
LOGLINE = ("When her grandmother dies, a spreadsheet-minded analyst must recreate a lost kueh recipe before the shophouse "
           "is sold in 30 days, or lose the last thing her family built.")
CHARS = [
 ("lead", "Mei Lin Tan", "to keep Ah Ma's shop open", "the ondeh-ondeh recipe card is missing and the shophouse sells in 30 days",
  "trusts numbers, not people: she will not ask for help",
  "27, low ponytail, pale blue office shirt with rolled sleeves, thin silver watch", "I can fix this. I just need the numbers."),
 ("opponent", "Vivian Lau", "the ondeh-ondeh recipe, to launch it in 40 KuehLab outlets", "the recipe was never written down in full",
  "pride: she believes Ah Ma owed her the recipe",
  "52, sharp grey bob, cream blazer, jade bangle", "Your grandmother promised it to me first."),
 ("ally", "Darren Koh", "to close the sale and please his father", "he has loved this shop since he was a boy",
  "avoids conflict: he tells each side what it wants to hear",
  "30, short hair, white shirt, lanyard, property folder under one arm", "Thirty days, Mei Lin. After that, the shop is sold."),
]
EPISODES = [
 (1, "The Tin", "Mei Lin's hands open a dented biscuit tin: a row of recipe cards with one gap",
  "Darren arrives with the sale notice: the shophouse is sold in 30 days",
  "A voice note from Ah Ma plays: 'Don't trust Vivian...' and cuts off", 1, "Why must she not trust Vivian?"),
 (2, "The Offer", "A cream blazer sleeve slides SGD 50,000 in cash across the glass counter",
  "Vivian recites the recipe's ingredients almost exactly: she has made it before",
  "Vivian shows an old photo: young Vivian beside Ah Ma, who holds a recipe card torn in half", 2, "Who has the other half of the card?"),
 (3, "Half a Card", "Mei Lin peels back the tin's paper lining and finds half a recipe card",
  "She refuses Darren's help and bakes alone from half a recipe; the queue outside walks away",
  "Darren tastes one and says: 'This isn't hers. I ate hers every week for ten years.'", 3, "Can Darren taste his way to the missing half?"),
 (4, "The Regular", "Darren, sleeves rolled, tastes batch after batch with his eyes shut",
  "Mei Lin finds the buyer's name in Darren's folder: KuehLab Holdings",
  "The sale notice on the shutter has a new date: 3 days", 4, "Was Darren working for Vivian all along?"),
 (5, "The Other Half", "Mei Lin walks into a KuehLab outlet holding her half of the card",
  "Vivian reveals Ah Ma tore the card herself and gave each of them a half, so they would need each other",
  "Vivian holds her half over a lit stove flame", 5, "Will Vivian burn the only complete recipe?"),
 (6, "Ondeh Days", "The corner of the card catches fire above the flame",
  "Mei Lin stops grabbing for it, reads her half aloud and asks Vivian for help, for the first time",
  "Both names go up on the shop sign; under a loose floor tile, Darren finds a second tin", 5, "What is in the second tin?"),
]
BIBLE_REF = _csv(BIBLE_LEGEND + [BIBLE_HEAD, ["logline", "", LOGLINE, "", "", "", "", ""]] +
                 [["character", r, n, w, o, f, lk, fl] for r, n, w, o, f, lk, fl in CHARS] +
                 [["episode", str(n), t, h, tu, c, str(s), q] for n, t, h, tu, c, s, q in EPISODES])

ARC_CHECK = '''#!/usr/bin/env python3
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
'''

# ------------------------------------------------------------------ Lab 3
TOOL_LIMITS = f"""WHAT AI VIDEO DOES WELL AND WHERE IT BREAKS (as at 20 Nov 2026; tools change fast, so test one shot before you plan)
{NOTE}

WRITE TO THESE STRENGTHS
- One character, one action, 3 to 10 seconds.
- Close-ups, inserts of hands and objects, slow camera moves.
- Mood: light through shutters, steam, rain on a five-foot way.
- A still image with a slow push-in, carried by voice-over.

PLAN AROUND THESE WEAK SPOTS
- Readable text (notices, phone screens, signs): type it in the editor instead.
- Two or more characters interacting in one frame: shoot two singles.
- The same face across shots: generate ONE character sheet and attach it to every shot.
- Long takes with several actions: split them.
- Exact lip-sync on long lines: keep lines short, or put the line over a reaction shot or as voice-over.
- Hands doing fine work: frame wider, shorter, or cut away.

THREE COVERAGE DECISIONS (one per shot)
generate = the video model makes the shot.
imply    = sound, a reaction or a cutaway tells it; nothing new is generated.
editor   = built in LahLah Video: typed text, title cards, phone screens, the end card.
"""
BEAT_HEAD = ["beat", "start_sec", "end_sec", "what_happens", "purpose"]
BEATS1 = [("hook", 0, 3, "Hands open a dented biscuit tin: recipe cards with one gap", "an image that asks a question"),
          ("setup", 3, 20, "Mei Lin alone in the dark shop; old photo of Ah Ma; she counts the cards again", "who she is and what is missing"),
          ("turn", 20, 34, "Darren at the door with the sale notice: 30 days", "new information changes what she wants"),
          ("escalation", 34, 52, "Mei Lin alone again; her phone buzzes: a voice note from Ah Ma", "the stakes become personal"),
          ("cliffhanger", 52, 60, "Ah Ma's voice: 'Don't trust Vivian...' cut to black, end card", "an open question that is not answered")]
BEAT_T = _csv([BEAT_HEAD] + [[b, "", "", "", ""] for b in ("hook", "setup", "turn", "escalation", "cliffhanger")])
BEAT_REF = _csv([BEAT_HEAD] + [list(map(str, r)) for r in BEATS1])
SCRIPT_REF = """THE KUEH HEIRESS · EPISODE 1 · THE TIN  (47 spoken words)

0:03  VO (Mei Lin)        Ah Ma left me forty-one recipes.
0:08  VO (Mei Lin)        The one that paid for this shop is gone.
0:20  DIALOGUE (Darren)   Thirty days, Mei Lin. After that, the shop is sold.
0:27  DIALOGUE (Mei Lin)  To who?
0:30  DIALOGUE (Darren)   I can't say.
0:44  VO (Ah Ma, voice note)  Mei Mei, if you are hearing this, the tin is yours now.
0:53  VO (Ah Ma, voice note)  One thing. Don't trust Vivian...
0:58  END CARD (typed in the editor)  EP 2 · TOMORROW 8PM
"""
SHOT_HEAD = ["shot", "start_sec", "end_sec", "framing", "subject", "action", "location", "sound", "coverage"]
SHOTS = [
 (1, 0, 3, "ECU", "hands with a silver watch and a dented biscuit tin", "the lid lifts to show recipe cards with one gap", "shop counter", "SFX lid scrape", "generate"),
 (2, 3, 11, "MCU", "Mei Lin, low ponytail, blue office shirt", "she counts the cards with one finger", "shop interior, night", "VO Mei Lin", "generate"),
 (3, 11, 20, "insert", "old photograph of Ah Ma at the counter in 1978", "slow push-in on the still image", "shop interior", "VO Mei Lin, room tone", "editor"),
 (4, 20, 27, "MS", "Darren, white shirt, property folder", "he steps through the shutter and holds out a sheet of paper", "shop doorway", "DIALOGUE Darren", "generate"),
 (5, 27, 34, "insert", "the sale notice: SOLD IN 30 DAYS", "typed notice over a blurred shop still", "shop doorway", "DIALOGUE Mei Lin, Darren", "editor"),
 (6, 34, 44, "CU", "Mei Lin, face in the upper third", "she looks from the paper to the tin", "shop interior, night", "SFX phone buzz, room tone", "generate"),
 (7, 44, 53, "insert", "phone on the counter showing a voice-note waveform", "the waveform plays", "shop counter", "VO Ah Ma", "editor"),
 (8, 53, 60, "CU", "Mei Lin's reaction, then black", "her eyes lift from the phone", "shop interior, night", "VO Ah Ma cut off, silence, end card", "imply"),
]
SHOT_T = _csv([SHOT_HEAD] + [[str(i), "", "", "", "", "", "", "", ""] for i in range(1, 7)])
SHOT_REF = _csv([SHOT_HEAD] + [list(map(str, r)) for r in SHOTS])

SHOT_CHECK = '''#!/usr/bin/env python3
"""Usage: python3 scripts/shot_check.py outputs/shot-list.csv
Checks a vertical shot list against the seven coverage rules in the lab sheet."""
import csv, re, sys
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")) if (r.get("start_sec") or "").strip()]
def f(r, k):
    try: return float(r[k])
    except (ValueError, KeyError, TypeError): return None
lens = [(f(r, "end_sec") or 0) - (f(r, "start_sec") or 0) for r in rows]
total = sum(lens); cov = [(r.get("coverage") or "").strip().lower() for r in rows]
TEXT = re.compile(r"notice|sign\\b|readable|typed|title card|end card|phone screen|waveform|caption", re.I)
MULTI = re.compile(r"\\band then\\b|\\bthen\\b|;", re.I)
two = re.compile(r"\\btwo-shot\\b|\\bboth\\b|\\btogether\\b", re.I)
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
'''

# ------------------------------------------------------------------ Lab 4
DISCLOSURE = f"""DISCLOSURE, RIGHTS AND LIKENESS CHECKLIST (read before you generate)
{NOTE}

BEFORE YOU GENERATE
[ ] No real person: no celebrity, politician, colleague or relative by name or by photo, unless you hold their written consent.
[ ] No real brand, logo or shop sign, and no copyrighted character.
[ ] No voice cloned from a real person without their written consent.
[ ] Check your tool's terms for commercial use on the plan you are on.

BEFORE YOU PUBLISH
[ ] TikTok: creators must label AI-generated content that contains realistic images, audio or video. Switch on the AI-generated label.
[ ] YouTube: disclose AI-generated or altered content that seems realistic (for example, a realistic scene that did not occur). Tick the altered-content box at upload.
[ ] Say in the caption or the pinned comment that the series is AI-generated fiction.
[ ] The client has approved the episode.

Sources (checked 20 Nov 2026): support.tiktok.com "AI-generated content"; support.google.com/youtube/answer/14328491 "Disclosing use of GenAI content".
"""
LOG_HEAD = ["shot", "version", "tool", "prompt", "result_vs_script", "change_made", "accepted"]
# Reference Prompt Log: every row is a real result from the trainer's Muse test on 28 Nov 2026 (labs/trainer-reference/muse-test/).
_P1 = ("SHOT TYPE: extreme close-up, static camera, vertical 9:16. SUBJECT: a woman's hands with a thin silver watch, opening a dented vintage biscuit tin on a glass counter. "
       "ACTION: the lid lifts; inside are handwritten recipe cards in a row, with one empty gap between them. LIGHTING: one warm tungsten bulb from above, deep teal shadows, dust in the light. "
       "STYLE: photorealistic drama, shallow depth of field, 35mm film grain, slow and tense. AUDIO: metal lid scrape, quiet room tone, no music, no speech. "
       "AVOID: readable handwriting, extra fingers, camera shake, text on screen.")
_P2 = ("REFERENCES: Image 1 = TinSheet v2, Image 2 = ShopNight. SHOT TYPE: extreme close-up from directly above, static camera, vertical 9:16. "
       "SUBJECT: the hands of a 27-year-old woman, short unpainted nails, thin silver watch on the left wrist, opening the tin from Image 1 on the glass counter from Image 2. "
       "ACTION: the lid lifts; inside, blank cream cards stand in a row with one empty slot. LIGHTING: one warm tungsten bulb from above, deep teal shadows, dust in the light. "
       "STYLE: photorealistic drama, shallow depth of field, 35mm film grain, slow and tense. AUDIO: metal lid scrape, quiet room tone, no music, no speech. "
       "AVOID: handwriting, readable text, extra fingers, camera shake.")
_P3 = _P2.replace("REFERENCES: Image 1 = TinSheet v2, Image 2 = ShopNight.", "REFERENCES: Image 1 is the dented floral tin, Image 2 is the empty shop.")
_PM = ("REFERENCES: Image 1 = ShopNight, Image 2 = MeiLinSheet v2, Image 3 = TinSheet. SHOT TYPE: close-up, slow push-in, vertical 9:16, face in the upper third of the frame. "
       "SUBJECT: the same woman as Image 1: low ponytail, pale blue office shirt with rolled sleeves, thin silver watch. ACTION: she looks down at the tin from Image 3, then up towards the door, breathing out once. "
       "LIGHTING: warm tungsten key from above right, teal fill from the street, the shop from Image 2. STYLE: photorealistic drama, shallow depth of field, 35mm film grain. "
       "CAST: Mei Lin, and nobody else. AVOID: a second person, a change of outfit or hairstyle, text on screen, looking into the lens.")
_PD = ("SHOT TYPE: medium shot, static camera, vertical 9:16, his face in the upper third. SUBJECT: a man, 30, short hair, white shirt, lanyard, property folder under one arm, and nobody else. "
       "ACTION: he steps through a half-open shutter and holds out a blank sheet of paper; his lips move as if saying one short line. LIGHTING: blue streetlight behind him, warm bulb on his face. "
       "STYLE: photorealistic drama, shallow depth of field, 35mm film grain. AUDIO: shutter rattle as he enters, quiet room tone, no music, no speech. "
       "AVOID: readable text on the paper, lettering or labels on any object, a second person.")
LOG_REF = _csv([LOG_HEAD,
 ["MeiLinSheet", "1", "Muse Image", "Character reference sheet, landscape 16:9, three panels side by side on plain mid-grey: one fictional woman, 27, Singaporean Chinese, low ponytail, pale blue office shirt with sleeves rolled, dark trousers, flat black shoes, thin silver watch on the left wrist; panel 1 full body FRONT cropped at the neck with NO head, panel 2 full body BACK, panel 3 FACE close-up; exactly one face on the sheet; no text.", "one face only, in panel 3; but the watch is on the left wrist in panel 1 and the right wrist in panel 2", "", "no"],
 ["MeiLinSheet", "2", "Muse Image", "Same prompt, with one change: 'The thin silver watch is on her LEFT wrist in every panel.'", "watch on the left wrist in both body panels; face, outfit and layout unchanged", "WATCH: on her LEFT wrist in every panel", "yes"],
 ["TinSheet", "1", "Muse Image", "Prop reference sheet, landscape 16:9, plain mid-grey: six views of ONE dented vintage biscuit tin with faded floral print: closed front; closed three-quarter; lid off from above with a row of handwritten recipe cards and one empty gap; close-up of the gap; lining peeled back; half a torn card beside the tin; no readable handwriting.", "same tin and dents in all six views; but view 3 shows no clear empty slot and view 6 is a scrap, not half a card", "", "no"],
 ["TinSheet", "2", "Muse Image", "Same prompt, with views 3 and 4 changed: 'five blank cream recipe cards standing in a row with ONE obvious empty slot where a sixth card is missing'; 'close-up of that single empty slot'.", "one clear empty slot in view 3 and its close-up in view 4; the slot is wider than one card", "VIEWS 3 AND 4: five blank cards and ONE obvious empty slot", "yes"],
 ["ShopNight", "1", "Muse Image", "Empty interior of a small heritage kueh shop in a Singapore shophouse at night, vertical 9:16, three-quarter view from the doorway: glass counter with bamboo steamers, green-and-white mosaic floor, shelves with glass jars, one warm tungsten bulb, blue streetlight through the shutter slats; no people; no readable signs.", "matches; the back shelves are sharper than 'shallow depth of field' and one small label on a far shelf", "", "yes"],
 ["1", "1", "Muse Video", _P1, "10 s, 720x1280; a red tin, not the TinSheet tin; older hands with red nails; handwriting on the cards", "", "no"],
 ["1", "2", "Muse Video", _P2, "right tin, young hands, blank cards, one slot; but the word 'TinSheet' is printed on the tin and the camera pushes in from a wide view", "REFERENCES, SHOT TYPE, SUBJECT, ACTION and AVOID all changed: breaks the one-change rule, so each effect cannot be told apart", "no"],
 ["1", "3", "Muse Video", _P3, "lettering gone; tin, hands, blank cards and slot right; camera still pushes in from wide, not top-down; accepted and trimmed to the 3 s where the slot shows", "REFERENCES: describe the images by content, not by name", "yes"],
 ["6", "1", "Muse Video", _PM, "5 s; face, ponytail, shirt, watch, tin and shop match the sheets; the push-in overshoots to a profile close-up; her line was quiet and late, so it is dubbed from a voice file", "", "yes"],
 ["4", "1", "Muse Video", _PD, "10 s; action, lanyard, folder and blank paper match; but he does not read as a Joo Chiat local because the prompt gave no ethnicity, and he looks towards the lens; next version adds 'Singaporean Chinese'", "", "yes"],
 ["voice-mei-lin", "1", "Muse voice", "Mei Lin, voice Paloma (avocado_v2:paloma), speed 115: 'I can fix this.'", "1.4 s; young, quick; British accent: no Singapore voice in the catalogue", "", "yes"],
 ["voice-ah-ma", "1", "Muse voice", "Ah Ma, voice note, voice Myrtle (avocado_v2:myrtle), speed 80: 'Mei Mei, if you are hearing this, the tin is yours now. One thing. Don't trust Vivian...'", "14.8 s; elderly and warm; American accent", "", "yes"],
 ["voice-darren", "1", "Muse voice", "Darren, voice Twenty (avocado_v2:Twenty), speed 110: 'Thirty days, Mei Lin. After that, the shop is sold.'", "4.2 s; young adult male, quick; American accent", "", "yes"],
 ["DISCLOSURE", "", "", "All video, images and voices in Episode 1 are AI-generated. AI label ON for TikTok, Reels and Shorts; caption states 'AI-generated fiction'. No real person, brand or cloned voice.", "", "", ""],
])
LOG_T = _csv([LOG_HEAD, ["MeiLinSheet", "1", "", "", "", "", ""], ["TinSheet", "1", "", "", "", "", ""], ["ShopNight", "1", "", "", "", "", ""], ["1", "1", "", "", "", "", ""],
              ["1", "2", "", "", "", "", ""], ["DISCLOSURE", "", "", "", "", "", ""]])
ASSET_LIST = f"""REFERENCE ASSETS FROM THE TRAINER'S MUSE TEST (28 Nov 2026; use them if you reach Muse's usage limit)
{NOTE}

In labs/trainer-reference/muse-test/ (real Muse output; the sheet images are chat-size previews):
MeiLinSheet.webp           character sheet v1: front without the head, back, face close-up (watch swaps wrists)
MeiLinSheet-v2.webp        character sheet v2: the watch on her left wrist in every panel (accepted)
TinSheet.webp              prop sheet v1: six views of the tin (the single empty slot is not clear)
ShopNight.webp             the empty shop at night, three-quarter view, vertical 9:16
shot-01-hook-muse.mp4      Shot 1 v1, no references: a different tin, older hands (10 s)
shot-01-hook-v2-muse.mp4   Shot 1 v2, tin attached: right tin and hands, but "TinSheet" printed on the tin (10 s)
shot-06-meilin-muse.mp4    Shot 6, three sheets attached: face, shirt, watch, tin and shop match (5 s)
rough-cut-muse.mp4         Muse's ffmpeg rough cut: Shot 1 + Shot 6 + Mei Lin's voice + caption + freeze + end card (10 s)
Voices used: Mei Lin = Paloma (speed 115), Ah Ma = Myrtle (speed 80), Darren = Twenty (speed 110).
Built in the editor: the 1978 photograph push-in (shot 3), the sale notice (shot 5), the phone waveform (shot 7), the end card.
"""
PROMPT_LOG_CHECK = '''#!/usr/bin/env python3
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
'''

# ------------------------------------------------------------------ Lab 5
SAFE_ZONES = f"""SAFE ZONES FOR A 1080 x 1920 VERTICAL FRAME (a working rule for all three platforms)
{NOTE}

Top 10% (0 to 192 px)        keep clear: the app shows its tabs and search here
Middle 70% (192 to 1536 px)  faces in the upper part; captions in the lower part
Bottom 20% (1536 to 1920 px) keep clear: the app shows the caption, account name and progress bar here
Right edge, lower half       keep clear: like, comment and share buttons sit here

CAPTIONS
Two lines at most. About 60 px or larger. White text on a dark band or with a dark outline.
Centre the caption block between 1150 px and 1500 px from the top. Correct every name by hand.

EXPORT
1080 x 1920, 30 frames per second, MP4 (H.264), stereo audio. Dialogue peaks near -6 dB; music 12 to 18 dB below the dialogue.
Each platform draws its buttons in slightly different places and changes them without notice: always preview on a real phone before you publish.
"""
EDL_HEAD = ["shot", "in_sec", "out_sec", "length_sec", "reason_for_the_cut", "continuity_fix"]
EDL_REF = _csv([EDL_HEAD] + [[str(n), str(a), str(b), str(b - a), why, fix] for n, a, b, why, fix in [
  (1, 0, 3, "cut the moment the gap is seen: the question is asked", ""),
  (2, 3, 11, "cut on her finger stopping at the gap", ""),
  (3, 11, 20, "photo ends when the voice-over line ends", ""),
  (4, 20, 27, "cut on his hand reaching out: the paper finishes the move in shot 5", "flipped shot 4 so Darren looks screen-left, towards Mei Lin"),
  (5, 27, 34, "hold the notice long enough to read twice", ""),
  (6, 34, 44, "phone buzz starts 10 frames before the cut to pull us into shot 7", "matched colour of shots 2 and 6: same warm adjustment pasted on both"),
  (7, 44, 53, "waveform holds while Ah Ma speaks", ""),
  (8, 53, 60, "cut to black on the half-finished word", "")]] +
  [["META:captions_in_safe_zone", "", "", "", "yes", ""], ["META:dialogue_peak_db", "", "", "", "-6", ""],
   ["META:music_below_dialogue_db", "", "", "", "15", ""], ["META:export", "", "", "", "1080x1920 30fps mp4", ""]])
EDL_T = _csv([EDL_HEAD] + [[str(i), "", "", "", "", ""] for i in range(1, 7)] +
             [["META:captions_in_safe_zone", "", "", "", "", ""], ["META:dialogue_peak_db", "", "", "", "", ""],
              ["META:music_below_dialogue_db", "", "", "", "", ""], ["META:export", "", "", "", "", ""]])
EDIT_CHECK = '''#!/usr/bin/env python3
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
    m = re.search(r"-?\\d+(\\.\\d+)?", meta.get(k, "")); return float(m.group()) if m else None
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
'''

# ------------------------------------------------------------------ Lab 6: mock analytics for Episodes 1 to 3
def _curve(anchors, length):
    """Piecewise-linear retention (% still watching) from (second, pct) anchors; one value per second, 0..length."""
    out = []
    for s in range(length + 1):
        for (a, pa), (b, pb) in zip(anchors, anchors[1:]):
            if a <= s <= b:
                out.append(round(pa + (pb - pa) * (s - a) / (b - a), 1)); break
    return out
EP_LEN = {1: 60, 2: 62, 3: 58}
ANCHORS = {
 1: [(0, 100), (1, 86), (3, 71), (13, 64), (19, 53), (34, 48.5), (52, 43), (60, 41)],     # drop 13-19: voice-over explains the photo
 2: [(0, 100), (1, 84), (3, 68), (27, 59), (34, 46), (40, 43), (55, 35.5), (62, 33)],     # drop 27-34: the turn arrives at second 40
 3: [(0, 100), (1, 74), (4, 52), (10, 49), (43, 40), (49, 31), (58, 30)],                 # 0-4: recap card; 43-49: music over dialogue, no captions
}
CURVES = {e: _curve(ANCHORS[e], EP_LEN[e]) for e in (1, 2, 3)}
SUMMARY = {1: dict(views=48200, likes=3910, comments=412, shares=655, follows=820),
           2: dict(views=31900, likes=2105, comments=268, shares=301, follows=290),
           3: dict(views=24600, likes=1290, comments=143, shares=118, follows=95)}
ANALYTICS = _csv([["episode", "second", "retention_pct"]] + [[e, s, CURVES[e][s]] for e in (1, 2, 3) for s in range(EP_LEN[e] + 1)])
ANALYTICS_SUM = _csv([["episode", "length_sec", "views", "likes", "comments", "shares", "follows"]] +
                     [[e, EP_LEN[e]] + [SUMMARY[e][k] for k in ("views", "likes", "comments", "shares", "follows")] for e in (1, 2, 3)])
BEATS_123 = _csv([["episode", "start_sec", "end_sec", "beat", "what_is_on_screen", "what_we_hear"]] + [
 [1, 0, 3, "hook", "hands open the tin: one gap in the recipe cards", "lid scrape"],
 [1, 3, 11, "setup", "Mei Lin counts the cards", "VO: Ah Ma left me forty-one recipes"],
 [1, 11, 20, "setup", "slow push-in on a 1978 photograph of Ah Ma", "VO explains who Ah Ma was and that she founded the shop"],
 [1, 20, 34, "turn", "Darren at the shutter; the sale notice: 30 days", "dialogue"],
 [1, 34, 52, "escalation", "Mei Lin alone; phone buzzes; waveform", "Ah Ma's voice note begins"],
 [1, 52, 60, "cliffhanger", "Mei Lin's eyes lift; black; end card", "'Don't trust Vivian...' cut off"],
 [2, 0, 3, "hook", "cash slides across the glass counter", "paper on glass"],
 [2, 3, 27, "setup", "Vivian walks the shop, touching the jars", "Vivian talks about the old days"],
 [2, 27, 40, "setup", "Vivian and Mei Lin talk across the counter, two alternating close-ups", "twelve seconds of polite conversation about rent"],
 [2, 40, 55, "turn", "Vivian recites the ingredients from memory", "dialogue"],
 [2, 55, 62, "cliffhanger", "the old photo: a recipe card torn in half", "music sting"],
 [3, 0, 4, "recap", "title card: 'Previously on The Kueh Heiress' over a montage", "music only"],
 [3, 4, 10, "hook", "Mei Lin peels back the tin's lining: half a card", "paper tearing"],
 [3, 10, 43, "escalation", "she bakes alone; the queue outside thins", "kitchen sounds, short lines"],
 [3, 43, 49, "turn", "Darren tastes one; Mei Lin asks if it is right", "loud music over the dialogue; captions missing for these 6 seconds"],
 [3, 49, 58, "cliffhanger", "Darren: 'This isn't hers.'", "dialogue, music drops out"],
])
METRICS = f"""METRIC DEFINITIONS USED IN THIS LAB
{NOTE}

retention_pct              the percentage of viewers still watching at that second. Second 0 is 100.
viewed vs swiped away      retention at second 3: the share of viewers who stayed instead of swiping to the next video.
completion rate            retention at the last second of the episode.
engagement rate            (likes + comments + shares) divided by views.
follow rate                follows divided by views.
steepest drop              the largest fall in retention across any 6-second window that starts at second 4 or later.
                           The fall in the first three seconds is the swipe decision; it is read separately as viewed vs swiped away.

HOW TO READ A DROP
1. Note the seconds. 2. Find the beat on screen in data/beat-sheets-ep1-3.csv. 3. Name the cause: STRUCTURE, SCRIPT or EDIT.
STRUCTURE = a beat is late, missing or in the wrong place.   SCRIPT = a line or scene does not earn its time.
EDIT = pace, sound, captions or a visible join.

The names of these metrics differ by platform. YouTube Studio shows 'Viewed vs swiped away' for Shorts; TikTok and Instagram report
average watch time and the share who watched the full video. The reading method is the same.
"""
PUB_T = _csv([["field", "value"]] + [[k, ""] for k in ("title", "caption", "hashtags", "cover_frame", "ai_label", "post_time", "pinned_comment")])
PLAN_HEAD = ["kind", "finding", "evidence", "cause", "change_for_episode_4", "how_we_will_know"]
PLAN_T = _csv([PLAN_HEAD, ["STRUCTURE", "", "", "", "", ""], ["SCRIPT", "", "", "", "", ""], ["EDIT", "", "", "", "", ""]])
PLAN_REF = _csv([PLAN_HEAD,
 ["STRUCTURE", "Episode 2 lost 11 points in 6 seconds and finished at 33% completion; Episode 3 kept only 52% at second 4", "Ep 2, seconds 28 to 34; Ep 3, seconds 0 to 4", "the turn arrives at second 40 after 37 seconds with no new information; a recap card delays the hook of Episode 3",
  "Land the turn of Episode 4 by second 25: open on Darren tasting with no recap card, and reveal the buyer's name at second 22", "Episode 4 completion rate 41% or higher, the level of Episode 1; viewed vs swiped away 65% or higher at second 3"],
 ["SCRIPT", "Episode 1 lost 11 points in 6 seconds", "Ep 1, seconds 13 to 19", "the voice-over explains what the 1978 photograph already shows",
  "Cut every line that describes the picture; give the photograph 4 seconds with one line of 6 words or fewer", "no 6-second window in Episode 4 loses more than 6 points"],
 ["EDIT", "Episode 3 lost 9 points in 6 seconds", "Ep 3, seconds 43 to 49", "music drowns the dialogue and captions are missing",
  "Keep music 15 dB under dialogue and caption every line", "no spoken line in Episode 4 loses more than 4 points"],
])
RETENTION_REPORT = '''#!/usr/bin/env python3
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
'''
CHANGE_PLAN_CHECK = '''#!/usr/bin/env python3
"""Usage: python3 scripts/change_plan_check.py outputs/change-plan.csv
Checks a Change Plan: one structural, one scripting and one editing change, each tied to evidence and a target metric."""
import csv, re, sys
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")) if (r.get("kind") or "").strip()]
kinds = sorted(r["kind"].strip().upper() for r in rows)
VAGUE = ("more engaging", "better", "improve the", "more interesting", "optimise", "optimize")
def g(r, k): return (r.get(k) or "").strip()
checks = [
 ("three rows: STRUCTURE, SCRIPT and EDIT", kinds == ["EDIT", "SCRIPT", "STRUCTURE"]),
 ("each finding states a number", all(re.search(r"\\d", g(r, "finding")) for r in rows) and bool(rows)),
 ("each evidence names the episode and the seconds", all(re.search(r"ep(isode)?\\.?\\s*\\d", g(r, "evidence"), re.I) and re.search(r"second", g(r, "evidence"), re.I) for r in rows) and bool(rows)),
 ("each cause names what was on screen", all(len(g(r, "cause").split()) >= 5 for r in rows) and bool(rows)),
 ("each change is specific enough for an editor", all(len(g(r, "change_for_episode_4").split()) >= 8 and not any(v in g(r, "change_for_episode_4").lower() for v in VAGUE) for r in rows) and bool(rows)),
 ("each change has a target metric with a number", all(re.search(r"\\d", g(r, "how_we_will_know")) for r in rows) and bool(rows)),
]
bad = 0
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name); bad += not ok
print("RESULT: CHANGE PLAN OK" if not bad else f"RESULT: {bad} RULE(S) TO FIX")
'''

# ------------------------------------------------------------------ what goes where
FILES = {
 "01": dict(data={"series-brief.txt": BRIEF, "episode-teardown-template.csv": TEARDOWN_T, "format-sheet-template.csv": FORMAT_T},
            scripts={"format_check.py": FORMAT_CHECK}),
 "02": dict(data={"series-brief.txt": BRIEF, "reference-format-sheet.csv": FORMAT_REF, "series-bible-template.csv": BIBLE_T},
            scripts={"arc_check.py": ARC_CHECK}),
 "03": dict(data={"reference-series-bible.csv": BIBLE_REF, "tool-limits.txt": TOOL_LIMITS, "beat-sheet-template.csv": BEAT_T, "shot-list-template.csv": SHOT_T},
            scripts={"shot_check.py": SHOT_CHECK}),
 "04": dict(data={"reference-shot-list.csv": SHOT_REF, "reference-script-ep1.txt": SCRIPT_REF, "prompt-log-template.csv": LOG_T,
                  "disclosure-checklist.txt": DISCLOSURE, "reference-assets-list.txt": ASSET_LIST},
            scripts={"prompt_log_check.py": PROMPT_LOG_CHECK}),
 "05": dict(data={"reference-beat-sheet.csv": BEAT_REF, "reference-shot-list.csv": SHOT_REF, "reference-prompt-log.csv": LOG_REF,
                  "safe-zones.txt": SAFE_ZONES, "edit-decision-list-template.csv": EDL_T},
            scripts={"edit_check.py": EDIT_CHECK}),
 "06": dict(data={"analytics-ep1-3.csv": ANALYTICS, "analytics-summary.csv": ANALYTICS_SUM, "beat-sheets-ep1-3.csv": BEATS_123,
                  "metric-definitions.txt": METRICS, "publishing-pack-template.csv": PUB_T, "change-plan-template.csv": PLAN_T,
                  "reference-edit-decision-list.csv": EDL_REF},
            scripts={"retention_report.py": RETENTION_REPORT, "change_plan_check.py": CHANGE_PLAN_CHECK}),
}
# Reference answers for the trainer (written to labs/trainer-reference/); each must pass its lab's checker (build_labs.py asserts it).
REFERENCE = {"format-sheet.csv": (FORMAT_REF, "01", "format_check.py", "FORMAT OK"),
             "series-bible.csv": (BIBLE_REF, "02", "arc_check.py", "ARC OK"),
             "shot-list.csv": (SHOT_REF, "03", "shot_check.py", "SHOT LIST OK"),
             "prompt-log.csv": (LOG_REF, "04", "prompt_log_check.py", "PROMPT LOG OK"),
             "edit-decision-list.csv": (EDL_REF, "05", "edit_check.py", "EDIT OK"),
             "change-plan.csv": (PLAN_REF, "06", "change_plan_check.py", "CHANGE PLAN OK")}
REFERENCE_TEXT = {"beat-sheet-ep1.csv": BEAT_REF, "script-ep1.txt": SCRIPT_REF}

DESCR = {
 "series-brief.txt": "The Ondeh Days brief: the shop, the story ingredients, the brand rules.",
 "episode-teardown-template.csv": "Log one real episode beat by beat.", "format-sheet-template.csv": "The format rules for your series: fill in every row.",
 "reference-format-sheet.csv": "A completed Format Sheet, if you missed Lab 1.", "series-bible-template.csv": "Logline, three characters and six episode rows.",
 "reference-series-bible.csv": "The trainer's series bible, if you missed Lab 2.", "tool-limits.txt": "What AI video does well and where it breaks.",
 "beat-sheet-template.csv": "Five timed beats for Episode 1.", "shot-list-template.csv": "One row per shot, with a coverage decision.",
 "reference-shot-list.csv": "The trainer's Episode 1 shot list, if you missed Lab 3.", "reference-script-ep1.txt": "The trainer's Episode 1 script (47 spoken words).",
 "prompt-log-template.csv": "Every prompt, its result and the one change you made.", "disclosure-checklist.txt": "Rights, likeness and platform AI labels.",
 "reference-assets-list.txt": "What the trainer's Muse test produced, if you reach your usage limit.", "reference-beat-sheet.csv": "Episode 1 beats to cut against.",
 "reference-prompt-log.csv": "The trainer's Prompt Log.", "safe-zones.txt": "Where faces and captions go in a 1080 x 1920 frame; export settings.",
 "edit-decision-list-template.csv": "Every cut with its reason, plus caption, sound and export rows.",
 "analytics-ep1-3.csv": "Per-second retention for Episodes 1 to 3 (mock data).", "analytics-summary.csv": "Views, likes, comments, shares and follows per episode (mock data).",
 "beat-sheets-ep1-3.csv": "What was on screen, second by second, in Episodes 1 to 3.", "metric-definitions.txt": "What each number means and how to read a drop.",
 "publishing-pack-template.csv": "Title, caption, cover frame, AI label, post time.", "change-plan-template.csv": "Three changes for Episode 4, each tied to a number.",
 "reference-edit-decision-list.csv": "The trainer's Episode 1 edit decision list.",
}
SDESCR = {
 "format_check.py": "Checks your Format Sheet against the eight format rules.", "arc_check.py": "Checks your series bible: characters, six episodes, rising stakes, honest cliffhangers.",
 "shot_check.py": "Checks your shot list: length, one action per shot, readable text built in the editor.",
 "prompt_log_check.py": "Checks your Prompt Log: five-part prompts, one change per version, one accepted version, disclosure.",
 "edit_check.py": "Checks your edit decision list: length, pace, a continuity fix, captions, sound and export.",
 "retention_report.py": "Reads the analytics and prints the swipe-away rate, completion, engagement and the steepest drops.",
 "change_plan_check.py": "Checks your Change Plan: one structural, one scripting and one editing change, each with a target.",
}
