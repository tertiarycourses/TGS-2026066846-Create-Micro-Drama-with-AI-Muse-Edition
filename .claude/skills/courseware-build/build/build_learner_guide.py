#!/usr/bin/env python3
"""Generate the Learner Guide: courseware/LG-<title>.docx and its Markdown mirror LG-<title>.md at the repo root.

Same single source as the deck: every concept spec in content_t1..t6.py is printed with its explanation, its
items and (for diagram slides) the rendered slide as a figure; every lab is printed in full from data_labs.py.
Order per topic: Key Concepts for Lab N, then Lab N, then Reflect, so knowledge always precedes its lab.
Figures come from build/_render/s-NNN.png (written by build_courseware.sh from the deck PDF)."""
import importlib, json, os, sys
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_BREAK

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import course_data as C
import content_v4
from data_labs import LABS, PP_EVIDENCE
import mock_data as M
import prodoc
from version_history import VERSIONS

def _find_repo(start):
    env = os.environ.get("COURSE_REPO")
    if env and os.path.isdir(env): return env
    d = start
    for _ in range(8):
        d = os.path.dirname(d)
        if os.path.isdir(os.path.join(d, "courseware")) and os.path.isdir(os.path.join(d, "labs")): return d
    raise SystemExit("repo not found")
REPO = _find_repo(HERE); ASSETS = os.path.join(os.path.dirname(HERE), "assets")
MAP = json.load(open(os.path.join(HERE, "slide_map.json")))
SPEC_SLIDE = json.load(open(os.path.join(HERE, "spec_slides.json")))
RENDER = os.path.join(HERE, "_render")
FIG_KINDS = ("phone", "beats", "chart", "storyboard", "timeline", "bignum", "charsheet", "angles", "covers", "chain", "ladder", "shot", "frames")
GREY = RGBColor(0x55, 0x5B, 0x66); WHITE = RGBColor(0xFF, 0xFF, 0xFF)

doc = Document(); MD = []
normal = doc.styles["Normal"]; normal.font.name = "Arial"; normal.font.size = Pt(11)
prodoc.style_headings(doc)
prodoc.add_cover_page(doc, "Learner Guide", C.TITLE, C.VERSION.lstrip("v"),
                      org_logo=os.path.join(ASSETS, "tertiary-infotech-logo.png"), course_logo=None, course_code=C.COURSE_CODE)
prodoc.add_version_control(doc, VERSIONS)
prodoc.add_toc(doc)
MD += [f"# Learner Guide: {C.TITLE}", "", f"**{C.ORG}** · {C.UEN} · TGS Ref No: {C.COURSE_CODE} · Version {C.VERSION.lstrip('v')} ({C.VERSION_DATE})", "",
       "| Version | Effective date | Summary of changes | Author |", "|---|---|---|---|"] + [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in VERSIONS] + [""]

# ---------------------------------------------------------------- writers (DOCX + Markdown together)
def H(t, l=1, new_page=False):
    h = doc.add_heading(t, level=l); MD.extend(["", "#" * (l + 1) + " " + t, ""])
    if new_page: h.paragraph_format.page_break_before = True   # not an empty page-break paragraph: that leaves a blank page when the page before is full
def P(t, italic=False, size=11, color=None, bold=False):
    p = doc.add_paragraph(); r = p.add_run(t); r.italic = italic; r.bold = bold; r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    p.paragraph_format.space_after = Pt(6)
    MD.extend([("*" + t + "*") if italic else (("**" + t + "**") if bold else t), ""])
def LEAD(label, t):
    p = doc.add_paragraph(); r = p.add_run(label + " "); r.bold = True; r.font.size = Pt(10.5)
    r2 = p.add_run(t); r2.font.size = Pt(10.5); p.paragraph_format.space_after = Pt(6)
    MD.extend([f"**{label}** {t}", ""])
def BUL(items, numbered=False, keep=False):   # keep=True: the whole list stays on one page (v4: a quiz answer left 80 characters alone on a page)
    for i, it in enumerate(items, 1):
        if numbered:   # typed numbers: Word's "List Number" style keeps counting across the whole document (QA: a list began at 21)
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Inches(0.25); p.paragraph_format.first_line_indent = Inches(-0.25)
            p.add_run(f"{i}.  ").font.size = Pt(10.5)
        else:
            p = doc.add_paragraph(style="List Bullet")
        if isinstance(it, tuple):
            r = p.add_run(it[0] + ": "); r.bold = True; r.font.size = Pt(10.5); p.add_run(it[1]).font.size = Pt(10.5)
            MD.append((f"{i}. " if numbered else "- ") + f"**{it[0]}:** {it[1]}")
        else:
            p.add_run(it).font.size = Pt(10.5); MD.append((f"{i}. " if numbered else "- ") + it)
        p.paragraph_format.space_after = Pt(2)
        if keep: p.paragraph_format.keep_together = True; p.paragraph_format.keep_with_next = i < len(items)
    MD.append("")
def TBL(head, body, widths=None):
    t = doc.add_table(rows=0, cols=len(head)); t.style = "Table Grid"
    c = t.add_row().cells
    for i, h in enumerate(head):
        c[i].text = ""; r = c[i].paragraphs[0].add_run(str(h)); r.bold = True; r.font.size = Pt(9.5); r.font.color.rgb = WHITE; prodoc._shade_cell(c[i], "1F6FEB")
    for row in body:
        c = t.add_row().cells
        for i, v in enumerate(row):
            c[i].text = ""; r = c[i].paragraphs[0].add_run(str(v)); r.font.size = Pt(9.5); r.bold = (i == 0)
    n = len(head); w = list(widths or [6.8 / n] * n)
    # no column narrower than its longest word (LibreOffice breaks the word mid-letter otherwise): take the space from the widest columns
    need = [max((len(x) for v in [head[i]] + [row[i] for row in body] for x in str(v).replace("/", " ").replace("-", " ").split()), default=1) * 0.088 + 0.2 for i in range(n)]
    for i in range(n):
        if w[i] < need[i]:
            d = need[i] - w[i]; w[i] = need[i]; j = max(range(n), key=lambda k: w[k] - need[k]); w[j] -= d
    prodoc.set_widths(t, w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    esc = lambda v: str(v).replace("|", "/").replace("\n", " ")
    MD.extend(["| " + " | ".join(esc(h) for h in head) + " |", "|" + "---|" * n] + ["| " + " | ".join(esc(v) for v in row) + " |" for row in body] + [""])
def CODE(t):
    tb = doc.add_table(rows=1, cols=1); tb.style = "Table Grid"; cell = tb.rows[0].cells[0]; prodoc._shade_cell(cell, "F3F1EB"); cell.text = ""
    for i, ln in enumerate(t.split("\n")):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(0); r = p.add_run(ln if ln else " "); r.font.name = "Consolas"; r.font.size = Pt(8.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    MD.extend(["```", t, "```", ""])
FIG = [0]
def FIGURE(slide_no, caption, width=6.2):
    path = os.path.join(RENDER, f"s-{slide_no:03d}.png")
    if not os.path.exists(path): return
    FIG[0] += 1
    p = doc.add_paragraph(); p.alignment = 1; p.add_run().add_picture(path, width=Inches(width))
    cp = doc.add_paragraph(); cp.alignment = 1; r = cp.add_run(f"Figure {FIG[0]}: {caption} (slide {slide_no})"); r.italic = True; r.font.size = Pt(9); r.font.color.rgb = GREY
    MD.extend([f"*Figure {FIG[0]}: {caption} (deck slide {slide_no})*", ""])
def BREAK():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

def spec_out(sp, level=3, prefix=""):
    """Print one concept spec: heading, pitch, explanation, the slide as a figure where it is a diagram, then its content."""
    k = sp["k"]; H(prefix + sp["t"], level)
    if sp.get("s"): P(sp["s"], italic=True, color=GREY)
    P(sp.get("x", ""))
    if k in FIG_KINDS and sp["t"] in SPEC_SLIDE: FIGURE(SPEC_SLIDE[sp["t"]], sp["t"])
    if k == "cards": BUL([(a, b) for a, b, *_ in sp["items"]])
    elif k == "rows": BUL([(t, d) for _, t, d in sp["items"]])
    elif k == "compare":
        for hd, _, bl in (sp["left"], sp["right"]): P(hd, bold=True); BUL(bl)
    elif k == "table": TBL(sp["head"], sp["body"], [w * 6.8 / sum(sp["colw"]) for w in sp["colw"]] if sp.get("colw") else None)
    elif k == "timeline": TBL(["Episode", "Stakes", "Open question"], [(a, b, c) for a, b, c in sp["nodes"]], [2.2, 0.8, 3.8])
    elif k in ("loop", "flow"): BUL([(t, d) for _, t, d in sp["steps"]], numbered=True)
    elif k == "statement": P(sp["big"].replace("\n", " "), bold=True); P(sp.get("small", ""))
    elif k == "bignum": TBL(["Figure", "What it measures", "Detail"], sp["nums"], [1.1, 2.2, 3.5])
    elif k == "phone":
        if sp.get("points"): BUL([(t, d) for _, t, d in sp["points"]])
    elif k == "beats":
        TBL(["Beat or shot", "From", "To"], [(lab or "(link)", f"{a} s", f"{b} s") for lab, a, b in sp["segs"]], [3.0, 1.9, 1.9])
        if sp.get("cards_"): BUL(sp["cards_"])
    elif k == "chart": BUL(sp["takeaways"])
    elif k == "storyboard": TBL(["Shot", "Framing", "What happens", "Coverage"], sp["frames"], [1.5, 0.9, 3.3, 1.1])
    elif k == "video":
        BUL(sp["points"])   # long tutorials are trainer research only: no link or title in the Learner Guide
    elif k == "charsheet": BUL(sp["notes_"])
    elif k == "angles": TBL(["Frame", "What it does"], [(lab, d) for _, lab, d in sp["items"]], [1.9, 4.9])
    elif k in ("covers", "ladder"): BUL([(t, d) for _, t, d in sp.get("points") or sp.get("steps")])
    elif k == "chain": TBL(["Episode", "Opens on", "Stops one moment too early"], sp["eps"], [1.7, 2.55, 2.55])
    elif k == "frames": BUL([(a, b) for _, a, b in sp["items"]], numbered=True)
    elif k == "shot": BUL(sp["steps"])
    elif k == "prompt":
        CODE(sp["text"])
        if sp.get("side"): BUL([(t, d) for _, t, d in sp["side"]])
    if sp.get("tip"): LEAD("Tip:", sp["tip"])
    if sp.get("src") and k != "video": LEAD("Source:", sp["src"])

# ================================================================ front sections
H("About This Guide")
P(f"This Learner Guide accompanies the two-day course {C.TITLE} ({C.COURSE_CODE}). It follows the slide deck "
  f"({C.SHORT_TITLE}-{C.VERSION}, {MAP['end'] - 1} slides) topic by topic and prints every lab in full, so you can repeat the work after class.")
P("The course has three topics, in the order a real production works: Pre-Production, Production and Post-Production. Topic 1 is taught in three parts (1A, 1B, 1C) and Topic 3 in two (3A, 3B). "
  "Every part gives you the key concepts for its lab, then the lab itself, then questions to reflect on. A ten-question quiz on the LMS closes each topic.")
TBL(["Topic", "Software", "You leave with", "Practical Exam"], [(f"{s['num']}. {s['title']}", s["software"], s["outcome"], f"Task {s['num']}") for s in C.STAGES], [1.4, 1.7, 2.7, 1.0])
TBL(["Item", "Detail"], [("Course", f"{C.TITLE} · {C.COURSE_CODE}"), ("Training provider", f"{C.ORG} · {C.UEN}"),
     ("Skills", " and ".join(C.UNIQUE_SKILLS)),
     ("Duration", f"2 days. Day 1: {C.DAY_HOURS[1][0]} to {C.DAY_HOURS[1][1]}. Day 2: {C.DAY_HOURS[2][0]} to {C.DAY_HOURS[2][1]}, including 2 hours of assessment."),
     ("Mode", C.MODE_OF_TRAINING + ": " + ", ".join(C.METHODS.values()).lower()),
     ("Assessment", "Written Exam (60 minutes, open book) and Practical Exam (60 minutes) on Day 2 from 5:00 PM"),
     ("Course materials", "LMS: https://lms-tms.tertiaryinfotech.com/ · Lab Prompts page: prompts/index.html in the course folder")], [1.6, 5.2])

H("Learning Outcomes")
P("By the end of the course you will be able to:")
TBL(["LO", "Learning outcome", "Topic", "Assessed in"],
    [(lo.split(":")[0], lo.split(": ", 1)[1], C.unit_name(i + 1), C.LO_ASSESSED[i]) for i, lo in enumerate(C.LEARNING_OUTCOMES)], [0.6, 3.4, 1.7, 1.1])

H("Course Schedule")
for day in (1, 2):
    P(f"Day {day} ({C.DAY_HOURS[day][0]} to {C.DAY_HOURS[day][1]}): {C.DAY_THEMES[day]}", bold=True)
    rows_ = []
    for g in C.segments(day):
        if g["kind"] == "topic":
            tp = C.TOPICS[g["tn"] - 1]; rows_.append((f"{g['start']} – {g['end']}", C.unit_name(tp["num"]), tp["lo"]))
        else: rows_.append((f"{g['start']} – {g['end']}", g["text"].split(":")[0] if g["kind"] == "assess" else g["text"], "Assessment" if g["kind"] == "assess" else "—"))
    TBL(["Time", "Session", "LO"], rows_, [1.7, 4.2, 0.9])

H("Your Project: The Kueh Heiress for Ondeh Days")
P("Every lab works on one project. You are the showrunner of The Kueh Heiress, a six-episode vertical micro drama commissioned by Ondeh Days, "
  "a heritage kueh shop in Joo Chiat. The shop, the people and every figure are fictional and were written for this course.")
CODE(M.BRIEF.strip())
H("Tools and Set-up", 2)
BUL([("Meta Muse (muse.ai or the Muse app)", "The course's default video tool. Your writers' room in Labs 1 to 3 and 6, and your studio for Topic 2, Production: Muse Image for the sheets (Lab 3), Muse Video for the shots and Muse voices for the lines. "
      "Free with a weekly usage limit; in Singapore since 28 October 2026; 18 and over (check the sign-up screen). No Muse voice has a Singapore accent (course test). Keep one side chat per show."),
     ("The nine Muse skills (optional)", "Folders in labs/skills/, in Muse's own custom-skill format. Attach a zip in Muse and ask it to install the skill as a custom skill."),
     ("LahLah Drama (free, Mac and Windows)", "Topic 1, Pre-Production. Story and characters, episodes, shots, the character set, the location set and a prompt for every shot, with a check on every page. It needs no AI account when Writer is set to Practice (no AI). Labs 1 to 5."),
     ("LahLah Video (free, Mac and Windows)", "Topic 3, Post-Production. The edit and the quality check in Lab 5; the cover, credits, episodes and export in Lab 6. LahLah Drama opens your episode in it with one button."),
     ("CapCut desktop (capcut.com)", "A second choice for the edit if LahLah Video will not install."),
     ("A spreadsheet", "Excel, Numbers or Google Sheets, to fill in the CSV templates in every lab."),
     ("Python 3 (optional)", "Each lab has a checker script. If Python is not installed, paste the lab's check prompt into Muse instead, or attach the CSV and ask Muse to run the script on its own computer.")])
H("Install the Two Course Apps", 2)
P("Install both before Day 1 and open each one once. You need LahLah Drama 0.2.1 or later: an older copy has no picture prompts and no extra views, so download it again. On a Mac: Apple menu, About This Mac; 'Apple M…' means Apple silicon.")
TBL(["Your computer", "LahLah Drama (plan)", "LahLah Video (edit)"], [
    ("Mac, Apple silicon", C.GET_DRAMA + "LahLahDrama_aarch64.dmg", C.GET_VIDEO + "LahLahVideo_aarch64.dmg"),
    ("Mac, Intel", C.GET_DRAMA + "LahLahDrama_x64.dmg", C.GET_VIDEO + "LahLahVideo_x64.dmg"),
    ("Windows 10 or 11", C.GET_DRAMA + "LahLahDrama_x64-setup.exe", C.GET_VIDEO + "LahLahVideo_x64-setup.exe")], [1.3, 2.75, 2.75])
BUL([("First time on a Mac", "Drag the app into Applications and open it. If LahLah Drama is blocked: System Settings, Privacy & Security, scroll down, Open Anyway."),
     ("First time on Windows", "If a blue box appears: More info, then Run anyway."),
     ("Join the two apps", "In LahLah Video open Settings, then API, and switch on Allow API control. Do this once."),
     ("Check it works", "In LahLah Drama choose The Last Cup at the top left and open Storyboard. You should see the pictures of Episode 1.")])
H("Demo, Challenge, Capture, Upload", 2)
P("Every part follows the same pattern. Your trainer demonstrates a prompt on The Last Cup, the finished sample series. In the lab you follow the steps, then write a prompt of your own for The Kueh Heiress. "
  "You capture the result as a screenshot. In Labs 3, 4 and 5 you also keep the file (the Pre-Production Pack, the clip and the episode), because you upload it with your Practical Exam.")
H("How the Labs Fit Together", 2)
ev = {lab: task for task, lab in PP_EVIDENCE.items()}
TBL(["Lab", "You produce", "Minutes", "Feeds"],
    [(f"{L['label']}: {L['short']}", L["deliverables"][0], L["minutes"], f"Practical Exam Task {ev[L['num']]}" if L["num"] in ev else "Written Exam practice") for L in LABS], [1.7, 3.2, 0.7, 1.2])
P("The six labs are the course's hands-on learning activities: each one is a practice task on the same series, with a worked example from your trainer before it and a self-check after it.")
P("Lab folders: labs/lab-NN-…/ each hold LAB-NN-Instructions.pdf, data/, scripts/ and an empty outputs/ folder. If you missed a lab, the next lab's data/ folder "
  "contains a reference version of what you needed.")

# ================================================================ topics
for tp in C.TOPICS:
    n = tp["num"]; T = content_v4.load(n); L = LABS[n - 1]; st_ = tp["stage"]; first_ = n == st_["units"][0]
    if first_:
        H(f"Topic {st_['num']}: {st_['title']}", new_page=True)
        P(st_["pitch"], italic=True, color=GREY)
        FIGURE(MAP[st_["key"]], f"Topic {st_['num']}, {st_['title']}: software, outcome and parts", 4.2)
        LEAD("Software:", st_["software"] + "."); LEAD("You leave with:", st_["outcome"] + ".")
        LEAD("Day and time:", f"Day {st_['day']}, {st_['minutes']} minutes. {st_['los']}.")
        TBL(["Part", "What it covers", "Lab"], [(C.unit_name(u), "; ".join(C.TOPICS[u - 1]["items"]) + ".", f"{LABS[u - 1]['label']}: {LABS[u - 1]['short']} ({LABS[u - 1]['minutes']} min)") for u in st_["units"]], [2.0, 3.4, 1.4])
    H(C.unit_name(n), new_page=True)
    LEAD("Learning outcome:", C.LEARNING_OUTCOMES[n - 1])
    LEAD("Day and time:", f"Day {tp['day']}, {tp['minutes']} minutes. Slides {MAP[f't{n}']} to {MAP[f't{n}end'] - 1}. Assessed in the {C.LO_ASSESSED[n - 1]}.")
    P("In this part:"); BUL(tp["items"])
    H(f"Key Concepts for Lab {n}", 2)
    for sp in T.A: spec_out(sp)
    spec_out(T.DISCUSS, prefix="Discuss: ")
    for sp in T.DEMO1: spec_out(sp, prefix="Trainer demonstration: ")
    for sp in T.B: spec_out(sp)
    for sp in T.DEMO2: spec_out(sp, prefix="Trainer demonstration: ")
    H(f"{L['label']}: {L['title']}", 2)
    LEAD("Time:", f"{L['minutes']} minutes · {L['lo']} · folder labs/{L['slug']}/ · slides {MAP[f'lab{n}']} to {MAP[f'lab{n}end'] - 1}")
    P(L["hook"], italic=True)
    LEAD("Goal:", L["goal"])
    P(L["scenario"])
    LEAD("Tools:", L["tools"]); LEAD("Your call:", L["human"])
    P("You will hand in", bold=True); BUL(L["deliverables"])
    P("Before you start", bold=True); BUL(L["prereq"])
    P("How the lab runs", bold=True); FIGURE(MAP[f"lab{n}"] + 1, f"{L['label']} workflow")
    BUL([(t + (" (you)" if who == "you" else " (AI)"), d) for _, t, d, who in L["flow"]], numbered=True)
    for i, st in enumerate(L["steps"], 1):
        H(f"Step {i}: {st['title']}", 3)
        if st.get("body"): P(st["body"])
        if st.get("prompt"):
            LEAD("Prompt, paste into:", st.get("where", "your AI assistant")); CODE(st["prompt"])
        if st.get("cmd"): LEAD("Optional check (terminal, from the lab folder):", st["cmd"])
        if st.get("expect"): LEAD("You should see:", st["expect"])
        if st.get("shot"): LEAD("Screenshot:", f"Take the screenshot for {L['shot']} when this step is done. You will paste it into your Practical Exam paper.")
    c = L["own_prompt"]; H(f"{L['label']} Challenge: {c['title']}", 3)
    P(c["task"]); LEAD("Fill in this frame.", "The words are yours."); CODE(c["frame"])
    P("Your prompt must have", bold=True); BUL(c["must"])
    LEAD("Capture:", c["capture"]); LEAD("Upload:", c["upload"])
    H(f"{L['label']}: Test It (self-check)", 3)
    BUL(L["verify"])
    if L.get("check_cmd"): LEAD("Optional check:", L["check_cmd"])
    LEAD("Checkpoint:", L["check"])
    P("If something goes wrong", bold=True); TBL(["What you see", "What to do"], L["trouble"], [2.6, 4.2])
    LEAD("Finished early?", L["challenge"])
    H(f"Reflect on Topic {C.UNIT_LABEL[n]}", 2)
    P(T.DEBRIEF.get("s", "")); BUL([(a, b) for a, b, *_ in T.DEBRIEF["items"]])
    if getattr(T, "QUIZ", None):
        P("Check yourself", bold=True); doc.paragraphs[-1].paragraph_format.keep_with_next = True
        BUL([(q, f"Answer: {o[ok]}. {why}") for q, o, ok, why in T.QUIZ], keep=True)
    if n in content_v4.QUIZ_AT:
        z_ = content_v4.QUIZ_AT[n]; H(f"Topic {z_} Quiz: {st_['title']}", 2)
        P(f"Topic {z_} ends with a ten-question quiz. Sign in at https://lms-tms.tertiaryinfotech.com/, open this course, choose Lesson and open Topic {z_}. The quiz is the last item. Every answer comes with a reason. It is practice and does not count towards your assessment.")

# ================================================================ closing sections
H("Assessment Guide", new_page=True)
P("The assessment is on Day 2 from 5:00 PM. Take the Assessment digital attendance and complete the TRAQOM survey first, then sit the two papers in order.")
TBL(["Paper", "What it assesses", "Time", "What to bring"],
    [("Written Exam: Written Assessment, Short Answer Questions (WA-SAQ)", "LO1 and LO6: the micro drama format, viewing behaviour and platform conventions; reading episode performance data and deciding what to change",
      "60 minutes, open book", "Slides, this guide and your own lab notes"),
     ("Practical Exam: Practical Performance Assessment (PP)", "LO2 to LO5, one task for each topic. Task 1: your Pre-Production Pack (Lab 3). Task 2: your own prompt, its Prompt Log and the clip it made (Lab 4). Task 3: your edited, quality-checked episode (Lab 5)",
      "60 minutes", "Your own lab outputs: the pack (PDF), one clip from your own prompt and your exported episode (MP4)")], [2.0, 2.6, 1.0, 1.2])
BUL(["Answer each Written Exam question in one to three sentences, in your own words.",
     "For each Practical Exam task, paste one screenshot of your own work from the lab named in the task.",
     "For each task, also upload the file: the Pre-Production Pack (PDF), the clip from your own prompt and the finished episode. If a file is too big, upload it to your own Google Drive or to YouTube as Unlisted and paste the link into the paper.",
     "Work individually. No discussion and no help from an AI assistant during either paper.",
     "Upload your completed papers on the LMS at https://lms-tms.tertiaryinfotech.com/ and sign the Assessment Summary Record.",
     "You are assessed as Competent or Not Yet Competent. An assessor may ask you a short oral question to clarify an answer.",
     "A minimum of 75% attendance is required. An appeal process is available if you disagree with the outcome."])

H("Glossary")
TBL(["Term", "Meaning"], [
    ("Micro drama", "A scripted series told in vertical episodes of about one to three minutes, each ending on a reason to watch the next."),
    ("Genre", "The kind of story, and the feeling it promises: romance, revenge, family secret, hidden identity and so on."),
    ("Scene", "One place and one stretch of time. A new place or time starts a new scene."),
    ("Hook", "The first image or line, inside the first three seconds, that makes a viewer stay."),
    ("Turn", "New information, near the middle of an episode, that changes what the lead wants."),
    ("Cliffhanger", "The last image or line of an episode: an open question that the episode does not answer."),
    ("Series arc", "The one story that runs across all episodes, from the series question to its answer."),
    ("Stakes", "What the lead stands to lose. Stakes rise from episode to episode."),
    ("Logline", "The premise in one sentence: event, flawed lead, goal, deadline and what is lost."),
    ("Beat sheet", "The episode on one page: five beats with start and end times."),
    ("Shot list", "One row per shot: timing, framing, subject, action, location, sound and coverage."),
    ("Eyeline", "The direction a person looks. Two people in separate clips must look towards each other."),
    ("Cutaway", "A short shot of an object or a detail, used to hide a join between two shots."),
    ("Coverage", "How a moment reaches the screen: generate it, imply it or build it in the editor."),
    ("Pre-Production", "Topic 1. Everything decided before filming: story, script, shot list, character set, location set and prompts."),
    ("Production", "Topic 2. Turning the prompts and the reference pictures into clips and voices."),
    ("Post-Production", "Topic 3. Stitching, cutting, sound, captions, quality check, cover, credits and publishing."),
    ("Pre-Production Pack", "One file with the story, script, shot list, both picture sets and a prompt for every shot."),
    ("Character set", "The character sheets of everybody who appears more than once."),
    ("Location set", "One empty picture of every place, reused in every shot filmed there."),
    ("Quality check", "A separate pass after the edit: watch with the sound off, listen, play it on a phone, then run the Check tab."),
    ("Character sheet", "One generated reference image of a character, attached to every shot to keep the face consistent."),
    ("Backplate", "A generated still of an empty location, reused so the place does not change."),
    ("Prompt Log", "A record of every prompt version, its result against the script and the one change made."),
    ("Safe zone", "The part of a vertical frame that no app button or caption covers."),
    ("Edit decision list", "A record of every cut: shot, in, out, length and the reason."),
    ("Retention curve", "The share of viewers still watching at each second of an episode."),
    ("Viewed versus swiped away", "The share of viewers still watching at second three."),
    ("Completion rate", "The share of viewers still watching at the last second."),
    ("Engagement rate", "Likes plus comments plus shares, divided by views."),
    ("Change Plan", "Three decisions for the next episode, one structural, one scripting and one editing, each tied to a number.")], [1.9, 4.9])

H("Sources")
P("Facts and platform rules quoted in this guide were checked between 20 November and 25 December 2026. Platforms and tools change; check the page before you rely on a rule.")
BUL([f"{name}: {url}" for name, url in C.SOURCES.values()])
P(M.NOTE, italic=True, color=GREY)

prodoc.add_page_numbers(doc); prodoc.enable_update_fields(doc)
OUT = os.path.join(REPO, "courseware", f"LG-{C.SHORT_TITLE}.docx")
doc.core_properties.author = C.ORG; doc.core_properties.last_modified_by = C.ORG; __import__('prodoc').keep_tables_readable(doc); doc.save(OUT)
open(os.path.join(REPO, f"LG-{C.SHORT_TITLE}.md"), "w", encoding="utf-8").write("\n".join(MD).replace("\n\n\n", "\n\n") + "\n")
print(f"Saved {OUT}  ({FIG[0]} figures) and the Markdown mirror")
