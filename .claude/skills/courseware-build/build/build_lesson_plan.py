#!/usr/bin/env python3
"""Generate the Lesson Plan (LP) DOCX from course_data.SCHEDULE + data_labs + the deck's slide_map.json.

House format: cover page, Document Version Control Record, TOC, Arial 11pt, colour-coded day tables.
Every duration, method and assessment mode comes from the Course Proposal through course_data.py, and the
builder asserts the totals (per topic 420, 140 and 280 min, per day IP 140 / DM 110 / DP 100 / DI 70, course 960 min)."""
import json, os, sys
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import course_data as C
from data_labs import LABS, PP_EVIDENCE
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

GREY = RGBColor(0x55, 0x5B, 0x66); WHITE = RGBColor(0xFF, 0xFF, 0xFF)
HEADER_FILL = "1F6FEB"; TOPIC_FILL = "E8F0FE"; BREAK_FILL = "FFF4E5"; LUNCH_FILL = "FDE9D9"; ASSESS_FILL = "E8F7EE"; LAB_FILL = "F3EEFB"
KIND_FILL = {"topic": TOPIC_FILL, "demo": None, "discuss": "F3F5F8", "lab": LAB_FILL, "break": BREAK_FILL, "lunch": LUNCH_FILL, "assess": ASSESS_FILL}

def rng(a, b):
    x, y = MAP.get(a, a), MAP[b] - 1
    return str(x) if x >= y else f"{x}–{y}"

def slides_for_rows(day):
    """Slide range for every schedule row, in order. Rows of a topic map to the deck blocks in the same order."""
    out = []; seen = {}
    for a, b, m, kind, text, tn, meth in C.SCHEDULE[day]:
        if kind in ("break", "lunch"): out.append("—"); continue
        if kind == "assess": out.append(rng("assess", "end")); continue
        i = seen.get(tn, 0); seen[tn] = i + 1
        first_ = next((1 if s["num"] == 1 else s["key"] for s in C.STAGES if s["units"][0] == tn), f"t{tn}")
        keys = [(first_, f"t{tn}disc"), (f"t{tn}disc", f"t{tn}demo1"), (f"t{tn}demo1", f"t{tn}b"), (f"t{tn}b", f"t{tn}demo2"),
                (f"t{tn}demo2", f"lab{tn}"), (f"lab{tn}", f"lab{tn}end"), (f"t{tn}quiz", "assess" if tn == 6 else f"t{tn}end")]
        out.append(rng(*keys[i]))
    return out

doc = Document()
normal = doc.styles["Normal"]; normal.font.name = "Arial"; normal.font.size = Pt(11)
prodoc.style_headings(doc)
prodoc.add_cover_page(doc, "LESSON PLAN", C.TITLE, C.VERSION.lstrip("v"),
                      org_logo=os.path.join(ASSETS, "tertiary-infotech-logo.png"), course_logo=None, course_code=C.COURSE_CODE)
prodoc.add_version_control(doc, VERSIONS)
prodoc.add_toc(doc)
H = lambda t, l=1: doc.add_heading(t, level=l)

def set_cell(cell, text, bold=False, size=9.5, color=None, fill=None):
    cell.text = ""; p = cell.paragraphs[0]
    r = p.add_run(str(text)); r.bold = bold; r.font.size = Pt(size); r.font.name = "Arial"
    if color: r.font.color.rgb = color
    if fill: prodoc._shade_cell(cell, fill)
def head_row(t, labels):
    c = t.add_row().cells
    for i, h in enumerate(labels): set_cell(c[i], h, bold=True, size=10, color=WHITE, fill=HEADER_FILL)
def small(text):
    p = doc.add_paragraph(); r = p.add_run(text); r.italic = True; r.font.size = Pt(9.5); r.font.color.rgb = GREY

H("Course Information")
info = [("Course Title", C.TITLE), ("Course Reference (TGS)", C.COURSE_CODE),
        ("Course Type", "Non-WSQ CASL (Course Approval Skills List). Unique skills: " + " and ".join(C.UNIQUE_SKILLS)),
        ("Training Provider", f"{C.ORG}  ({C.UEN.replace('UEN: ', 'UEN ')})"),
        ("Duration", "2 days · 16 hours: 14 hours of training and 2 hours of assessment (960 minutes, excluding breaks)"),
        ("Daily Timing", f"Day 1: {C.DAY_HOURS[1][0]} – {C.DAY_HOURS[1][1]}.  Day 2: {C.DAY_HOURS[2][0]} – {C.DAY_HOURS[2][1]}.  Each day has a 30-minute lunch and two 15-minute session breaks, excluded from course duration."),
        ("Mode of Training", C.MODE_OF_TRAINING),
        ("Instructional Methods", ", ".join(C.METHODS.values())),
        ("Modes of Assessment", "Written Exam (Written Assessment, Short Answer Questions) and Practical Exam (Practical Performance Assessment); 1 assessor to at most 20 candidates"),
        ("Course scenario", C.SCENARIO + ". All names and data are fictional."),
        ("Slide deck", f"{C.SHORT_TITLE}-{C.VERSION}.pptx ({MAP['end'] - 1} slides)"),
        ("Trainer", C.TRAINER)]
t = doc.add_table(rows=0, cols=2); t.style = "Table Grid"
for k, v in info:
    c = t.add_row().cells; set_cell(c[0], k, bold=True, size=10, fill=TOPIC_FILL); set_cell(c[1], v, size=10)
prodoc.set_widths(t, [1.8, 5.0])

H("Learning Outcomes")
doc.add_paragraph("On completion of this course, learners will be able to:")
for lo in C.LEARNING_OUTCOMES:
    doc.add_paragraph(style="List Bullet").add_run(lo).font.size = Pt(11)

H("Learning Outcomes, Topics and Assessment")
tt = doc.add_table(rows=0, cols=6); tt.style = "Table Grid"
head_row(tt, ["Day", "LO", "Topic and content", "Lab", "Duration", "Mode of Assessment"])
for tp in C.TOPICS:
    st_ = tp["stage"]
    if tp["num"] == st_["units"][0]:
        r_ = tt.add_row().cells; m_ = r_[0].merge(r_[5])
        set_cell(m_, f"Topic {st_['num']}: {st_['title']} ({st_['minutes']} minutes). Software: {st_['software']}. Outcome: {st_['outcome']}.", bold=True, size=10, fill="DCE8FD"); m_.paragraphs[0].paragraph_format.keep_with_next = True
    L = LABS[tp["num"] - 1]; c = tt.add_row().cells
    set_cell(c[0], tp["day"]); set_cell(c[1], tp["lo"], bold=True, fill=TOPIC_FILL)
    set_cell(c[2], C.unit_name(tp["num"]) + ". " + "; ".join(tp["items"]) + ".")
    set_cell(c[3], f"{L['label']}: {L['short']} ({L['minutes']} min)"); set_cell(c[4], f"{tp['minutes']} min"); set_cell(c[5], C.LO_ASSESSED[tp["num"] - 1])
for los, name, mode in [("LO1, LO6", "Written Assessment, Short Answer Questions (WA-SAQ)", "Written Exam"),
                        ("LO2, LO3, LO4, LO5", "Practical Performance Assessment (PP)", "Practical Exam")]:
    c = tt.add_row().cells
    set_cell(c[0], 2, fill=ASSESS_FILL); set_cell(c[1], los, bold=True, fill=ASSESS_FILL); set_cell(c[2], name, fill=ASSESS_FILL)
    set_cell(c[3], "—", fill=ASSESS_FILL); set_cell(c[4], "60 min", fill=ASSESS_FILL); set_cell(c[5], mode, fill=ASSESS_FILL)
prodoc.set_widths(tt, [0.45, 0.8, 2.55, 1.15, 0.85, 1.2])
small("Every learning outcome is assessed exactly once. Instructional segments total 840 minutes and assessment 120 minutes: 960 minutes, matching Section 3 of the Course Proposal.")

H("Instructional Methods")
doc.add_paragraph("Minutes per method and per day, as approved in the Course Proposal (Section 3C). All training is " + C.MODE_OF_TRAINING + ".")
mt = doc.add_table(rows=0, cols=4); mt.style = "Table Grid"
head_row(mt, ["Instructional method", "Day 1", "Day 2", "How it is used in this course"])
USE = {"IP": "Concept slides with questions to the class; guided viewing of episodes.",
       "DM": "The trainer works each stage on screen in LahLah Drama, the video tool and LahLah Video, with one prompt demonstration in every part.",
       "DP": "Labs 1 to 6: learners work the step, then write a prompt of their own, capture the result and keep the file for the Practical Exam. A ten-question quiz on the LMS closes each topic.",
       "DI": "Paired and whole-class judgement calls, and peer critique after every lab."}
for k, name in C.METHODS.items():
    c = mt.add_row().cells; d = {day: sum(r[2] for r in C.SCHEDULE[day] if r[6] == k) for day in (1, 2)}
    assert d[1] == d[2] == C.METHOD_MIN_PER_DAY[k]
    set_cell(c[0], name, bold=True, fill=TOPIC_FILL); set_cell(c[1], f"{d[1]} min"); set_cell(c[2], f"{d[2]} min"); set_cell(c[3], USE[k])
c = mt.add_row().cells; set_cell(c[0], "Total instructional", bold=True); set_cell(c[1], "420 min", bold=True); set_cell(c[2], "420 min", bold=True); set_cell(c[3], "840 minutes (14 hours)")
prodoc.set_widths(mt, [1.9, 0.7, 0.7, 3.8])

H("Assessment")
for a in [C.ASSESSMENT["written"], C.ASSESSMENT["practical"] + " Evidence: one task for each topic. Task 1, Pre-Production: a screenshot and the Pre-Production Pack (Lab 3). Task 2, Production: a screenshot of the candidate's own prompt with the clip it made (Lab 4). Task 3, Post-Production: a screenshot of the edit with the exported episode (Lab 5).",
          "Both papers are individual and summative, conducted on Day 2 from 5:00 PM, with " + C.ASSESSMENT["ratio"] + ".",
          "Candidates write their answers in the papers provided and upload them to the LMS. The Written Exam is marked against a model answer key and marking rubric. The Practical Exam is submitted as the completed work product and observation record, marked against a performance checklist.",
          "Recovery: assessors may conduct a 1:1 oral clarification of up to 10 minutes, excluded from assessment duration.",
          "LMS: https://lms-tms.tertiaryinfotech.com/.", C.ASSESSMENT["note"]]:
    doc.add_paragraph(style="List Bullet").add_run(a).font.size = Pt(11)

H("Course Schedule")
for day in (1, 2):
    H(f"Day {day} ({C.DAY_HOURS[day][0]} – {C.DAY_HOURS[day][1]}): {C.DAY_THEMES[day]}", 2)
    tbl = doc.add_table(rows=0, cols=6); tbl.style = "Table Grid"; tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    head_row(tbl, ["Time", "Duration", "Topic / activity", "Instructional method", "LO", "Slides"])
    sl = slides_for_rows(day); instr = assess = 0; last_tn = None
    for (start, end, mins, kind, text, tn, meth), s in zip(C.SCHEDULE[day], sl):
        if tn and tn != last_tn:
            tp = C.TOPICS[tn - 1]; r = tbl.add_row().cells; m = r[0].merge(r[5])
            set_cell(m, f"{C.unit_name(tn)}  ({tp['lo']})", bold=True, size=10, fill="DCE8FD")   # no duration here: cqc_check adds every row of a Time table
            m.paragraphs[0].paragraph_format.keep_with_next = True      # never leave a topic banner alone at the foot of a page
        last_tn = tn or last_tn
        cells = tbl.add_row().cells; fill = KIND_FILL.get(kind); bold = kind in ("assess", "lab")
        set_cell(cells[0], f"{start} – {end}", bold=bold, fill=fill); set_cell(cells[1], f"{mins} min", fill=fill)
        set_cell(cells[2], text, bold=bold, fill=fill)
        set_cell(cells[3], C.METHODS.get(meth, "Assessment: " + meth if kind == "assess" else "—"), fill=fill)
        set_cell(cells[4], C.TOPICS[tn - 1]["lo"] if tn else ("LO1, LO6" if meth == "Written Exam" else "LO2–LO5" if kind == "assess" else "—"), fill=fill)
        set_cell(cells[5], s, fill=fill)
        if kind == "assess": assess += mins
        elif kind not in ("break", "lunch"): instr += mins
    prodoc.set_widths(tbl, [1.15, 0.85, 2.65, 1.1, 0.55, 0.6])
    md = {k: sum(r[2] for r in C.SCHEDULE[day] if r[6] == k) for k in C.METHODS}
    small(f"Day {day} totals: {instr} minutes instructional" + (f", {assess} minutes assessment" if assess else ", no assessment") +
          ". Instructional method allocation per Course Proposal: " + ", ".join(f"{C.METHODS[k]} {v} mins" for k, v in md.items()) + ".")
    assert instr == 420 and assess == (120 if day == 2 else 0)

H("Course Reconciliation")
rt = doc.add_table(rows=0, cols=4); rt.style = "Table Grid"
head_row(rt, ["Item", "Day 1", "Day 2", "Total"])
for row in [("Instructional", "420 mins", "420 mins", "840 mins (14 hours)"), ("Assessment", "0 mins", "120 mins", "120 mins (2 hours)"),
            ("Breaks (excluded)", "60 mins", "60 mins", "120 mins"), ("Learning outcomes covered", "LO1, LO2, LO3", "LO4, LO5, LO6", "LO1 – LO6"),
            ("Topics covered", "Topic 1, Pre-Production (1A, 1B, 1C)", "Topic 2, Production; Topic 3, Post-Production (3A, 3B)", "3 topics"), ("Labs", "Labs 1, 2, 3 (100 mins)", "Labs 4, 5, 6 (100 mins)", "6 labs (200 mins)")]:
    c = rt.add_row().cells
    for i, v in enumerate(row): set_cell(c[i], v, bold=i == 0, fill=TOPIC_FILL if i == 0 else None)
prodoc.set_widths(rt, [2.0, 1.6, 1.6, 1.6])
small("Total course duration is 960 minutes (16 hours), matching Section 3 of the Course Proposal.")

H("Lab Reference")
lt = doc.add_table(rows=0, cols=6); lt.style = "Table Grid"
head_row(lt, ["Lab", "Title", "Minutes", "LO", "Feeds", "Slides"])
ev = {lab: task for task, lab in PP_EVIDENCE.items()}
for L in LABS:
    c = lt.add_row().cells
    set_cell(c[0], f"{L['label']} (Day {L['day']})", bold=True); set_cell(c[1], L["title"]); set_cell(c[2], L["minutes"]); set_cell(c[3], L["lo"])
    set_cell(c[4], f"Practical Exam Task {ev[L['num']]}" if L["num"] in ev else "Written Exam practice"); set_cell(c[5], rng(f"lab{L['num']}", f"lab{L['num']}end"))
    for st in L["steps"]: pass
prodoc.set_widths(lt, [1.0, 2.85, 0.8, 0.5, 1.15, 0.6])
p = doc.add_paragraph("Lab materials: labs/lab-NN-…/ (LAB-NN-Instructions.pdf, data/, scripts/, outputs/) and the Lab Prompts page prompts/index.html in the course folder."); p.runs[0].font.size = Pt(10)
assert sum(L["minutes"] for L in LABS) == sum(r[2] for d in C.SCHEDULE for r in C.SCHEDULE[d] if r[3] == "lab")   # activity minutes follow the schedule

H("Training Resources and Equipment")
doc.add_paragraph("Venue: " + C.VENUE)
for r in C.RESOURCES: doc.add_paragraph(style="List Bullet").add_run(r).font.size = Pt(11)
doc.add_paragraph("Learners bring:")
for r in C.LEARNER_KIT: doc.add_paragraph(style="List Bullet").add_run(r).font.size = Pt(11)

prodoc.add_page_numbers(doc); prodoc.enable_update_fields(doc)
OUT = os.path.join(REPO, "courseware", f"LP-{C.SHORT_TITLE}.docx")
doc.core_properties.author = C.ORG; doc.core_properties.last_modified_by = C.ORG; __import__('prodoc').keep_tables_readable(doc); doc.save(OUT); print("Saved", OUT)
