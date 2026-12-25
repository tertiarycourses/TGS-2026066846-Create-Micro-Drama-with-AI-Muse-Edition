#!/usr/bin/env python3
"""Generate the slide deck for "Create Micro Drama with AI" (TGS-2026066846) in the Tertiary WSQ house
design (ccdeck: ivory and charcoal canvases, terracotta and teal, Cambria headings, icon cards).

Content: course_data.py (admin, schedule) + content_t1..t6.py (concept slides, regrouped into three topics by content_v4.py) + data_labs.py (six labs).
Order inside every topic follows the Lesson Plan rows: presentation, discussion, demonstration,
presentation, demonstration, the lab, debrief. Writes slide_map.json for the LP, LG, FG and AP."""
import json, os, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import course_data as C
from data_labs import LABS, PP_EVIDENCE
import ccdeck as K
import content_v4
import slides_v2 as V
import admin_v3 as AV
from ccdeck import (cover, section, cards, rows, timeline, loop, compare, table, image, statement, prompt, lab_intro,
                    lab_flow, hub, trainer, flow, tip, header, card, text, rich, icon, line, circle, box, picture,
                    bignum, phone, beats, chart, storyboard, notes, source, trainer_named,
                    ACC, ACC_D, TEAL, PLUM, CHAR, PANEL, WHITE, INK, MUTED, SOFT, LIGHT, IVORY, SERIF)

def _find_repo(start):
    env = os.environ.get("COURSE_REPO")
    if env and os.path.isdir(env): return env
    d = start
    for _ in range(8):
        d = os.path.dirname(d)
        if os.path.isdir(os.path.join(d, "courseware")) and os.path.isdir(os.path.join(d, "labs")): return d
    raise SystemExit("course repo not found (needs courseware/ and labs/)")
REPO = _find_repo(HERE)
A = os.path.join(REPO, "courseware", "assets")
SKILL_ASSETS = os.path.join(os.path.dirname(HERE), "assets")
def asset(*p): return os.path.join(A, *p)

D = K.Deck(C.TITLE, C.COURSE_CODE, C.SHORT_TITLE)
VER = C.VERSION.lstrip("v")
MARK = {}
def mark(k): MARK[k] = D.n + 1
def last(): return D.prs.slides[len(D.prs.slides) - 1]

# ---------------------------------------------------------------------- spec renderer
SPEC_SLIDE = {}   # spec title -> slide number (the Learner Guide prints the matching slide as a figure)
def render(spec, kick):
    """Draw one content spec with the matching ccdeck component; its explanation becomes the speaker notes."""
    k = spec["k"]; t = spec["t"]; sub = spec.get("s"); tp = spec.get("tip"); dark = spec.get("dark", False)
    if k == "cards":
        cols = spec.get("cols", 3); one_row = len(spec["items"]) <= cols
        cards(D, kick, t, spec["items"], sub=sub, cols=cols, dark=dark, tipt=tp, hi=spec.get("hi", ()),
              bottom=6.2 if (tp or spec.get("src")) else 6.6, desc_pt=(17 if cols <= 3 else 15 if cols == 4 else 14) if one_row else 14)
    elif k == "rows": rows(D, kick, t, spec["items"], sub=sub, dark=dark, tipt=tp)
    elif k == "compare": compare(D, kick, t, spec["left"], spec["right"], sub=sub, tipt=tp)
    elif k == "table": table(D, kick, t, spec["head"], spec["body"], sub=sub, colw=spec.get("colw"), tipt=tp, hi_col=spec.get("hi_col"), dark=dark)
    elif k == "timeline": timeline(D, kick, t, spec["nodes"], sub=sub, foot=tp, dark=spec.get("dark", True))
    elif k == "loop": loop(D, kick, t, spec["steps"], sub=sub, foot=tp, dark=dark)
    elif k == "flow": flow(D, kick, t, spec["steps"], sub=sub, dark=dark, tipt=tp)
    elif k == "statement": statement(D, kick, spec["big"], spec.get("small"), dark=spec.get("dark", True))
    elif k == "hub": hub(D, kick, t, spec["center"], spec["spokes"], sub=sub, foot=tp, dark=dark)
    elif k == "bignum": bignum(D, kick, t, spec["nums"], sub=sub, dark=spec.get("dark", True), tipt=tp)
    elif k == "phone": phone(D, kick, t, spec["phones"], spec.get("points"), sub=sub, tipt=tp, dark=dark)
    elif k == "beats": beats(D, kick, t, spec["segs"], spec["total"], spec.get("cards_"), sub=sub, tipt=tp, dark=dark)
    elif k == "chart": chart(D, kick, t, spec["cats"], spec["series"], spec["takeaways"], sub=sub, ytitle=spec.get("ytitle"), tipt=tp)
    elif k == "storyboard": storyboard(D, kick, t, spec["frames"], sub=sub, tipt=tp, dark=dark)
    elif k == "prompt": prompt(D, kick, t, spec["text"], sub=sub, side=spec.get("side"), label=spec.get("label", "PROMPT"), dark=dark)
    # v2.0 kinds (slides_v2.py)
    elif k == "video":   # house rule (7 Nov 2026): long tutorials are research only, cited in the trainer's notes, never linked for learners
        if "/shorts/" in spec["url"]: V.video(D, kick, t, spec["url"], spec["points"], sub=sub, src=spec.get("src"), dark=dark)
        else: cards(D, kick, t, [(a_, b_, ic) for (a_, b_), ic in zip(spec["points"], ("bolt", "loop", "rocket", "flag", "check"))], sub=sub, cols=len(spec["points"]),
                    dark=dark, tipt=tp, bottom=5.75 if tp else 6.2, desc_pt=16)
    elif k == "charsheet": V.charsheet(D, kick, t, asset(spec["path"]), spec["notes_"], sub=sub, label=spec.get("label"), tipt=tp)
    elif k == "angles": V.angles(D, kick, t, spec["items"], sub=sub, tipt=tp)
    elif k == "covers": V.covers(D, kick, t, spec["points"], sub=sub, tipt=tp)
    elif k == "chain": V.chain(D, kick, t, spec["eps"], sub=sub, tipt=tp)
    elif k == "ladder": V.ladder(D, kick, t, spec["steps"], sub=sub, tipt=tp)
    elif k == "frames": V.frames(D, kick, t, [(asset(p_), a_, b_) for p_, a_, b_ in spec["items"]], sub=sub, tipt=tp)
    elif k == "shot": V.shot(D, kick, t, asset(spec["path"]), spec["steps"], sub=sub, label=spec.get("label"), tipt=tp)
    else: raise SystemExit(f"unknown slide kind {k!r} in {t!r}")
    s = last()
    if spec.get("src") and k not in ("video",): source(D, s, spec["src"])
    notes(s, spec.get("x", t) + (f" Trainer research (not for learners; long video): {spec['src']}." if k == "video" and "/shorts/" not in spec["url"] else ""))
    SPEC_SLIDE[t] = D.n
    return s

# ====================================================================== ADMIN
mark("admin")
cover(D, f"CASL Course Code: {C.COURSE_CODE}", "Create Micro Drama\nwith AI",
      (f"{C.EDITION}  ·  " if C.EDITION else "") + f"Version {VER}  ·  {C.VERSION_DATE}", f"{C.ORG}\n{C.UEN}",
      "www.tertiarycourses.com.sg   |   enquiry@tertiaryinfotech.com   |   +65 6100 0613",
      logo=os.path.join(SKILL_ASSETS, "tertiary-infotech-logo.png"), badge=("MICRO DRAMA", "NARRATIVE DESIGN · VIDEO EDITING"))
notes(last(), "Welcome learners. Confirm the course title and code on the cover, then take AM digital attendance.")

s = D.new(); header(D, s, "Housekeeping", "Digital Attendance")
card(s, 0.6, 1.95, 7.6, 3.6); icon(s, "phone", 0.95, 2.25, 0.62)
text(s, 1.8, 2.3, 6.2, 0.5, "Attendance is mandatory for SSG funding.", 17, INK, bold=True, font=SERIF)
text(s, 0.95, 3.1, 7.0, 2.3, "Take AM, PM and Assessment digital attendance for every session.\nScan the SSG digital attendance QR code shown by your trainer with your phone camera.\n"
     "The TRAQOM survey and Assessment attendance are taken on assessment day.", 15, MUTED, lh=1.3)
card(s, 8.6, 1.95, 4.1, 3.6, fill=CHAR)
text(s, 8.6, 2.35, 4.1, 0.5, "Minimum", 20, SOFT, font=SERIF, align="c", autofit=False)
text(s, 8.6, 2.85, 4.1, 1.2, "75%", 60, ACC, bold=True, font=SERIF, align="c", autofit=False)
text(s, 8.6, 4.2, 4.1, 0.6, "attendance required", 18, SOFT, font=SERIF, align="c", autofit=False)
notes(s, "Show the SSG digital attendance QR code. Every learner scans it now (AM), after lunch (PM) and before the assessment.")

trainer(D, "Introduction", "[ Trainer Name ]", "[ Title / Role ]",
        [("grad", "Qualifications", ""), ("star", "Expertise", ""), ("briefcase", "Experience", ""), ("mail", "Contact / Profile", "")], template=True)
notes(last(), "Any trainer delivering this run fills in this card: name, title, qualifications, expertise, experience and contact.")
sys.path.insert(0, os.path.expanduser("~/.claude/skills/tertiary-ppt-design"))
try:
    import trainer_badges as TB
    BADGES = [(os.path.join(TB.ART, img) if os.path.exists(os.path.join(TB.ART, img)) else asset(img), nm) for img, nm in TB.BADGES]; CERT_LINE = TB.CERT_LINE
except Exception:   # the course copy of the assets and the line (kept in step by trainer_badges.py --fix)
    BADGES = [(asset("badge-claude-certified-architect-foundations.png"), "Badge Claude Certified Architect Foundations"),
              (asset("badge-claude-certified-developer-foundations.png"), "Badge Claude Certified Developer Foundations"),
              (asset("badge-claude-certified-associate.png"), "Badge Claude Certified Associate")]
    CERT_LINE = "Claude Certified Architect, Developer and Associate (CCAR-F, CCDV-F, CCAO-F); also PMP, AWS, Microsoft, CompTIA, CKA, CKAD."
trainer_named(D, "Introduction", "Dr. Alfred Ang", "AI Trainer & Engineer\nTertiary Infotech Academy",
              [("grad", "Qualifications", "PhD-qualified trainer specialising in AI, automation and software engineering."),
               ("video", "Expertise", "Builds generative-AI content workflows, from script to finished vertical video, and the agents behind them."),
               ("users", "Experience", "Trains professionals across Singapore on practical, project-based AI skills."),
               ("linkedin", "Profile", "linkedin.com/in/angchewhoe   ·   github.com/alfredang")], BADGES, CERT_LINE)
notes(last(), "Introduce the named trainer. If another trainer delivers this run, use the previous card instead.")

s = D.new(dark=True); header(D, s, "Introduction", "Let's Know Each Other", "Take a minute to introduce yourself to the class:")
for i, (ic, t) in enumerate([("user", "Your name and role"), ("briefcase", "What you make or market day to day"),
                             ("play", "The last short drama or series you could not stop watching"), ("target", "One story you want to tell by tomorrow evening")]):
    x = 0.6 + i * 3.08; card(s, x, 2.7, 2.9, 2.6, fill=K.PANEL, shadow=False)
    icon(s, ic, x + 1.12, 3.0, 0.66); text(s, x + 0.2, 3.9, 2.5, 1.2, t, 15, WHITE, bold=True, font=SERIF, align="c")
notes(s, "One minute per learner. Note who already edits video and who writes: pair them for the labs.")

cards(D, "Housekeeping", "Ground Rules", [
    ("Phones on silent", "Step out quietly for calls. Phones are welcome as viewing screens in the labs.", "phone"),
    ("Participate actively", "Pitch, critique and ask. No premise is too odd to test.", "chat"),
    ("Mutual respect", "Critique the cut, not the person. One conversation at a time.", "handshake"),
    ("Be punctual", "Return from breaks on time: the next lab starts without you.", "clock"),
    ("75% attendance", "Required for assessment and funding eligibility.", "check"),
    ("Generate responsibly", "No real people, no real brands, no cloned voices without consent.", "shield")], cols=3, bottom=5.9)
notes(last(), "Stress the last rule: learners generate only fictional people and brands in this course.")

V.course_map(D, C, LABS)
notes(last(), "Say the three words first: Pre-Production, Production, Post-Production. Topic 1 fills Day 1 and has three parts, 1A, 1B and 1C. Topic 2 is the first half of Day 2. Topic 3 has two parts, 3A and 3B. Every part ends with its own lab on the same series. "
              "Every card is a link: click one in Slide Show to jump there; each opener has a Course map button back here.")

cards(D, "What you'll achieve", "Learning Outcomes",
      [(f"{lo.split(':')[0]} · {C.LO_SHORT[i]}", lo.split(": ", 1)[1], C.LO_ICON[i]) for i, lo in enumerate(C.LEARNING_OUTCOMES)],
      cols=3, sub="Two skills run through the course: Narrative Design (LO1 to LO3) and Immersive Video Editing (LO4 to LO6).", desc_pt=12.5, bottom=6.6)
notes(last(), "Read the six outcomes. LO1 and LO6 are assessed in the Written Exam; LO2 to LO5 in the Practical Exam.")

for day in (1, 2):
    rows_ = []
    for g in C.segments(day):
        if g["kind"] == "topic":
            tp = C.TOPICS[g["tn"] - 1]
            nm = C.unit_name(tp['num']); first = not any(r[1].startswith(nm) for r in rows_)
            rows_.append((f"{g['start']} – {g['end']}", nm + (" · concepts, discussion and demonstration" if first
                          else f" (cont'd) · demonstration, Lab {tp['num']} ({LABS[tp['num'] - 1]['short']}) and debrief"), tp["lo"]))
        elif g["kind"] == "assess":
            rows_.append((f"{g['start']} – {g['end']}", g["text"].split(". Evidences")[0] + ".", "Assess"))
        else:
            rows_.append((f"{g['start']} – {g['end']}", g["text"], "—"))
    table(D, "Roadmap", f"Lesson Plan — Day {day} ({C.DAY_HOURS[day][0]} – {C.DAY_HOURS[day][1]})", ["Time", "Session", "LO"], rows_,
          colw=[2.4, 8.7, 1.0], size=12.5)
    notes(last(), f"Day {day} runs {C.DAY_HOURS[day][0]} to {C.DAY_HOURS[day][1]} and holds 420 minutes of teaching (" + ("all of Topic 1, Pre-Production" if day == 1 else "Topic 2, Production, then Topic 3, Post-Production") + "), two 15-minute breaks and a 30-minute lunch"
                  + ("; the Written Exam and Practical Exam follow from 5:00 PM." if day == 2 else "."))

s = D.new(); header(D, s, "Roadmap · Hands-on", "Six Labs, One Series: The Kueh Heiress",
                    "Every lab adds a layer to the same episode. By 5 pm tomorrow you have written, generated, edited and analysed it.")
for i, L in enumerate(LABS):
    r, c = divmod(i, 3); x = 0.6 + c * 4.1; y = 2.4 + r * 2.07; dk = L["day"] == 2
    card(s, x, y, 3.9, 1.95, fill=CHAR if dk else WHITE)
    text(s, x + 0.2, y + 0.14, 3.5, 0.3, f"{L['label'].upper()}  ·  DAY {L['day']}  ·  {L['minutes']} MIN  ·  {L['lo']}", 10, ACC, bold=True, autofit=False)
    icon(s, L["icon"], x + 0.2, y + 0.52, 0.5, fill=ACC if dk else TEAL)
    text(s, x + 0.85, y + 0.5, 2.9, 0.54, L["short"], 15, WHITE if dk else INK, bold=True, font=SERIF, minpt=11, anchor="m")
    text(s, x + 0.2, y + 1.15, 3.5, 0.72, L["deliverables"][0].split(": ", 1)[-1], 11, SOFT if dk else MUTED, minpt=8.5, lh=1.08)
tip(D, s, "Practical Exam evidence comes from your own lab work: Task 1, Pre-Production = Lab 3 · Task 2, Production = Lab 4 · Task 3, Post-Production = Lab 5.", y=6.55)
notes(s, "Show how each lab feeds the next. Labs 3, 4 and 5 each end with one screenshot and one file the Practical Exam asks for: the Pre-Production Pack, a clip and the finished episode.")
AV.pattern(D)

s = D.new(dark=True); header(D, s, "Your project", "Meet Ondeh Days and The Kueh Heiress",
                             "You are the showrunner. The client is a fictional heritage kueh shop in Joo Chiat. Every name and number is invented for this course.")
for i, (ic, t, d) in enumerate([
        ("store", "The client: Ondeh Days", "Hand-made kueh from one shophouse since 1978. Best seller: ondeh-ondeh with gula melaka. No marketing budget to speak of."),
        ("film", "The commission", "Six vertical episodes of 60 to 75 seconds, daily at 8.00 pm, on TikTok, Reels and Shorts. A story, not an advertisement."),
        ("users", "The ingredients", "Mei Lin, 27, an analyst who has not baked since she was twelve. A tin of recipe cards with one missing. A rival. A landlord's son. Thirty days."),
        ("shield", "The brand rules", "The shop is the setting, not the hero. No health or halal claims. No real people or brands. AI label on. Client approves before anything is public.")]):
    r, c = divmod(i, 2); x = 0.6 + c * 6.15; y = 2.6 + r * 2.0
    card(s, x, y, 5.95, 1.82, fill=K.PANEL, shadow=False); icon(s, ic, x + 0.28, y + 0.3, 0.6)
    text(s, x + 1.08, y + 0.24, 4.7, 0.46, t, 17, WHITE, bold=True, font=SERIF)
    text(s, x + 1.08, y + 0.74, 4.65, 1.0, d, 12.5, SOFT, minpt=10)
notes(s, "Introduce the course scenario. The brief is in every lab folder as data/series-brief.txt. Everything in it is fictional.")

AV.path(D)
AV.install(D)
cards(D, "Your toolkit", "Nine Muse Skills Do the Heavy Lifting", [
    ("micro_drama_showrunner", "Runs the whole show: brief, show notes, episode by episode, with two stops before any video is made. All labs.", "kanban"),
    ("micro_drama_story", "Premise, tropes, the four moves and the five story rules; writes the series bible and script. Labs 2 and 3.", "book"),
    ("muse_storyboard", "Shot sizes, angles and moves; one Muse Image frame per shot, checked before any video. Lab 3.", "camera"),
    ("muse_reference_sheets", "Character sheets (front without the head, back, face), props and places, with Muse Image. Lab 3.", "user"),
    ("muse_video", "Five-part prompts, one shot per clip, sheets attached, no speech in the clip; the Prompt Log. Lab 4.", "video"),
    ("muse_voice", "One fixed voice per character; every line as its own file, dubbed in the edit. Lab 4.", "megaphone"),
    ("micro_drama_edit", "LahLah Video, CapCut or all in Muse: freeze-frames, flashbacks, captions, the mix. Lab 5.", "film"),
    ("micro_drama_cover_trailer", "Portrait app covers (about 3:4; check the app's spec) and 9:16 covers, and a one-minute trailer script. Lab 6.", "image"),
    ("micro_drama_publish", "Release plan, free-to-paid money plan, Reels drafted for your approval, the analytics loop. Lab 6.", "chart")],
    sub="Each skill is a folder in labs/skills/. In Muse, attach its zip and type: Install this as a custom skill in ~/workspace/custom-skills/.",
    cols=3, desc_pt=11.5, bottom=6.65)
notes(last(), "Show labs/skills/README.md. Each skill is in Muse's own custom-skill format (skill.yaml and SKILL.md). Learners install the skills now: attach a zip in a "
              "Muse chat and ask Muse to install it as a custom skill; it confirms with its skill search. The same prompts are on the Lab Prompts page for anyone who "
              "prefers to paste them.")

s = D.new(); header(D, s, "Roadmap · Hands-on", "Lab Materials and the Lab Prompts Page",
                    "Everything you need is in the course folder: an instructions PDF, data, checkers and copy-ready prompts for every lab.")
for i, (ic, t, d) in enumerate([
        ("download", "Get the labs", "Download the course folder from the LMS, or from the course repository: Code → Download ZIP. Unzip it anywhere."),
        ("file", "Open the prompts page", "Double-click prompts/index.html. Pick your lab, click Copy, paste into your tool. It works offline."),
        ("folder", "Work in the lab folder", "labs/lab-NN-…/ holds the Instructions PDF, data/, scripts/ and an empty outputs/ for your work."),
        ("check", "Check every result", "Each lab ends with a checker and a checklist. A PASS is evidence; a feeling is not.")]):
    r, c = divmod(i, 2); x = 0.6 + c * 6.15; y = 2.5 + r * 1.7
    card(s, x, y, 5.95, 1.55); icon(s, ic, x + 0.25, y + 0.25, 0.56)
    text(s, x + 1.0, y + 0.2, 4.8, 0.42, t, 16, INK, bold=True, font=SERIF)
    text(s, x + 1.0, y + 0.64, 4.75, 0.85, d, 12.5, MUTED, minpt=10)
lk = text(s, 0.6, 6.05, 12.1, 0.36, f"Course repository:  {C.REPO_URL}", 13.5, TEAL, bold=True, autofit=False)
lk.click_action.hyperlink.address = C.REPO_URL
lk = text(s, 0.6, 6.42, 12.1, 0.36, f"Lab Prompts page:  {C.PROMPTS_URL}", 13.5, TEAL, bold=True, autofit=False)
lk.click_action.hyperlink.address = C.PROMPTS_URL
notes(s, "Have every learner open prompts/index.html now and press one Copy button to confirm it works on their laptop.")

image(D, "Course Portal", "Login to LMS and Download Course Material", asset("lms-tms-login.png"),
      caption="Log in at lms-tms.tertiaryinfotech.com with your registered email and the OTP sent to your inbox, "
              "then open this course to download the slides and the Learner Guide.")
notes(last(), "Learners sign in to the LMS now and download the slides PDF and Learner Guide.")
flow(D, "Learning Management System", "Download Course Material", [
    ("globe", "Open the LMS", "Go to lms-tms.tertiaryinfotech.com"),
    ("mail", "Send OTP", "Enter your registered email and click Send OTP."),
    ("lock", "Verify", "Key in the one-time password from your inbox."),
    ("folder", "Open the course", "Select Create Micro Drama with AI."),
    ("download", "Download", "Slides PDF and Learner Guide. Keep them for the open-book Written Exam.")])
notes(last(), "Walk the five steps on the projector while learners follow.")

mark("briefing")
cards(D, "Assessment", "Briefing for Assessment", [
    ("Clear your space", "Phones and other materials under the table or on the floor, unless the task needs them.", "inbox"),
    ("No recording", "No photos or recording of the assessment papers.", "camera"),
    ("What you may open", "Written Exam: slides, Learner Guide and your own lab notes. Practical Exam: your own lab outputs only.", "book"),
    ("Work individually", "No discussion and no help from an AI assistant during either paper.", "user"),
    ("Manage your time", "Written Exam 60 minutes, then Practical Exam 60 minutes.", "clock"),
    ("Appeals", "An appeal process is available if you disagree with the outcome.", "scale")], cols=3, bottom=5.9)
notes(last(), "Brief the rules before the papers are issued. The Written Exam is open book as stated in the Course Proposal. For the Practical Exam, candidates open only their own lab outputs.")

s = D.new(); header(D, s, "Assessment", "Assessment & Funding")
card(s, 0.6, 1.95, 6.0, 4.6); icon(s, "clipboard", 0.9, 2.25, 0.6)
text(s, 1.65, 2.3, 4.7, 0.5, "Final Assessment", 19, INK, bold=True, font=SERIF)
text(s, 0.95, 3.1, 5.4, 3.3, "•  Written Exam (WA-SAQ): 60 minutes, open book. LO1 and LO6.\n•  Practical Exam (PP): 60 minutes. LO2, LO3, LO4 and LO5, "
     "one task for each topic, evidenced by your own work from Labs 3, 4 and 5.\n•  Day 2, from 5:00 PM\n•  One assessor to at most 20 candidates\n•  Appeal process available", 13.5, MUTED, lh=1.25)
card(s, 6.85, 1.95, 5.85, 4.6, fill=CHAR); icon(s, "coins", 7.15, 2.25, 0.6)
text(s, 7.9, 2.3, 4.6, 0.5, "Criteria for Funding", 19, WHITE, bold=True, font=SERIF)
text(s, 7.2, 3.1, 5.3, 3.3, "Minimum 75% attendance\nBased on SSG digital attendance records.\n\nAssessed as 'Competent'\nComplete and pass both assessment components: the Written Exam and the Practical Exam.", 14, SOFT, lh=1.25)
notes(s, "Explain the two papers and the funding criteria: 75% attendance and Competent in both components.")

AV.uploads(D)

ASSESS_FLOW = [("clipboard", "TRAQOM", "Scan the TRAQOM QR code on the LMS and complete the survey."),
               ("phone", "Attendance", "Take the Assessment digital attendance (SSG QR)."),
               ("pen", "Assessment", "Sit the Written Exam (WA-SAQ), then the Practical Exam (PP)."),
               ("send", "Submit", "Upload your answers on the LMS, with your pack (PDF), your clip and your episode (MP4)."),
               ("check", "Sign the record", "Sign the Assessment Summary Record.")]
flow(D, "Assessment", "Assessment Flow", ASSESS_FLOW, sub="On assessment day, follow these five steps in order.")
notes(last(), "The five assessment steps, in order. They are repeated at the end of the deck.")

# ====================================================================== LABS
WHO = ("YOU", "AI")
def lab_block(L):
    kick = f"Topic {C.UNIT_LABEL[L['topic']]} · {L['label']} · {L['lo']}"
    mark(f"lab{L['num']}")
    lab_intro(D, dict(L, tools=L.get("tools_short", L["tools"])), kick, labels=("Tools", "Your call"), keys=("tools", "human"))
    s_ = last(); notes(s_, f"{L['label']} ({L['minutes']} minutes, Drill and Practice). Learners open labs/{L['slug']}/ and the Lab Prompts page. " + L["scenario"])
    lab_flow(D, dict(L, check=L["check"]), kick, who=WHO, sub="You decide at every step; the AI drafts, counts and generates.")
    notes(last(), "Walk the five steps before learners start. The terracotta cards are human decisions.")
    pr = [st for st in L["steps"] if st.get("prompt")]
    pick = [st for st in pr if st.get("slide")] or pr[:2]
    for st in pick[:2]:
        prompt(D, kick, st["title"], st["prompt"],
               side=[("chat", "Paste into", st.get("where", "your AI assistant")), ("check", "Expect", st.get("expect", "")), ("hand", "Your call", L["human"])],
               label=f"PROMPT  ·  copy it from the Lab Prompts page  ·  prompts/index.html#lab-{L['code']}")
        notes(last(), "Learners copy this prompt from the Lab Prompts page, not from the slide. " + st.get("expect", ""))
    if L.get("own_prompt"):
        c = L["own_prompt"]; V.challenge(D, kick, L)
        notes(last(), f"{L['label']} challenge. Learners write their own prompt; do not show them the trainer's version. {c['task']} They capture: {c['capture']} They upload: {c['upload']}")
    # verify slide with a troubleshooting band
    s = D.new(); header(D, s, kick, f"{L['label']} — Check Your Work, Then Fix What Fails", L["check"])
    card(s, 0.6, 2.45, 6.3, 4.3, fill=WHITE); icon(s, "list", 0.85, 2.65, 0.5, fill=TEAL)
    text(s, 1.5, 2.67, 5.2, 0.46, "You are done when", 16, INK, bold=True, font=SERIF, anchor="m")
    text(s, 0.9, 3.3, 5.75, 3.35, "\n".join("✓  " + v for v in L["verify"]), 12.5, MUTED, minpt=9.5, lh=1.16)
    card(s, 7.1, 2.45, 5.6, 4.3, fill=CHAR); icon(s, "alert", 7.35, 2.65, 0.5)
    text(s, 8.0, 2.67, 4.5, 0.46, "If something goes wrong", 16, WHITE, bold=True, font=SERIF, anchor="m")
    tr = L["trouble"][:4]; rh = 3.35 / len(tr)
    for i, (a, b) in enumerate(tr):
        y = 3.3 + i * rh
        text(s, 7.4, y, 5.1, 0.3, a, 12, ACC, bold=True, minpt=9.5)
        text(s, 7.4, y + 0.3, 5.1, rh - 0.34, b, 11.5, SOFT, minpt=9)
    notes(s, "Learners run the checker or the check prompt, then tick the list. " + (f"This lab's screenshot is the evidence for {L['shot']}." if L.get("shot") else ""))
    mark(f"lab{L['num']}end")

def scenario_extra(tn):
    """Slides that show the course series itself (rendered inside a topic's demonstration)."""

# ====================================================================== TOPICS
N_CONCEPT = {}
for tp in C.TOPICS:
    n = tp["num"]
    T = content_v4.load(n); kick = C.kicker(n); st_ = C.stage_of(n)
    L = LABS[n - 1]
    if n == 4: mark("day2")
    if n == st_["units"][0]:
        mark(st_["key"]); V.stage_open(D, C, st_, LABS)
        notes(last(), f"Topic {st_['num']} of 3: {st_['title']}, {st_['minutes']} minutes, {st_['los']}. Software: {st_['software']}. {st_['pitch']} Learners leave with: {st_['outcome']}. "
              + (f"It has {len(st_['units'])} parts; every part ends with a lab." if len(st_['units']) > 1 else "It has one lab."))
    mark(f"t{n}")
    V.topic_open(D, C, tp, L)
    notes(last(), f"{C.unit_name(n)} ({tp['lo']}, {tp['minutes']} minutes): {C.LEARNING_OUTCOMES[n - 1].split(': ', 1)[1]} Assessed in the {C.LO_ASSESSED[n - 1]}.")
    before = D.n
    if getattr(T, "POLL", None):
        q, opts, nt = T.POLL; V.poll(D, kick, q, opts, how="Scan the QR on the next slide to vote, or raise 1, 2, 3 or 4 fingers.")
        notes(last(), "Room poll. " + nt)
        V.live_poll(D, f"Topic {tp['label']}", kick, q, C.LIVE_POLLS[n], C.LIVEPOLL_URL, notes="If the app is down, run the poll by show of hands from the previous slide. " + nt)
    mark(f"t{n}a")
    for sp in T.A: render(sp, kick)
    if getattr(T, "QUOTE", None):
        q, who, qs = T.QUOTE; V.quote(D, q, who, kicker=f"Topic {tp['label']} · One line to remember", src=qs)
        notes(last(), "Read the line aloud and ask what it means for The Kueh Heiress. " + (qs or ""))
    mark(f"t{n}disc"); render(T.DISCUSS, kick + " · Discussion")
    mark(f"t{n}demo1")
    for sp in T.DEMO1: render(sp, kick + " · Demonstration")
    mark(f"t{n}b")
    for sp in T.B: render(sp, kick)
    mark(f"t{n}demo2")
    for sp in T.DEMO2: render(sp, kick + " · Demonstration")
    N_CONCEPT[n] = D.n - before
    lab_block(L)
    if getattr(T, "RECAP", None):   # v59 house rule: a live recap poll, not a clickable MCQ; the QUIZ items become the trainer's recap points
        mark(f"t{n}quiz"); rq, ro = T.RECAP
        V.live_poll(D, f"Topic {tp['label']}", kick, rq, C.LIVE_RECAP[n], C.LIVEPOLL_URL, label="Recap poll",
                    notes="Show the tally, then ask the biggest group why. Recap the topic with these questions: "
                          + " ".join(f"({i}) {q} Answer: {o[ok]}. {why}" for i, (q, o, ok, why) in enumerate(getattr(T, "QUIZ", []), 1)))
    mark(f"t{n}debrief"); render(T.DEBRIEF, kick + " · Discussion")
    if n in content_v4.QUIZ_AT:
        z = content_v4.QUIZ_AT[n]; mark(f"s{z}quiz"); render(content_v4.lms_quiz(z), f"Topic {z} · {st_['title']} · End-of-topic quiz")
    mark(f"t{n}end")

# ====================================================================== WRAP-UP
mark("wrap")
section(D, "Wrap-up", "From Blank Page to Published Episode", ["What you can now do", "Keep going", "Assessment", "Digital attendance"])
notes(last(), "Close the teaching content before the assessment briefing.")
cards(D, "Wrap-up", "What You Built in Two Days",
      [(f"{tp['label']} · {tp['short'][0].upper() + tp['short'][1:]}", d, tp["icon"]) for tp, d in zip(C.TOPICS, [
          "You timed a real episode and set the format rules for your own series.",
          "You built a logline, three characters and a six-episode arc that pulls viewers forward.",
          "You wrote a 60-second script and a shot list, then made the character set, the location set and a prompt for every shot.",
          "You turned the pack into clips, kept one face across the shots and logged every change.",
          "You stitched, cut, mixed and captioned a vertical episode in LahLah Video, and it passed the quality check.",
          "You gave the series a cover and credits, read retention to the second and chose three changes for Episode 4."])], cols=3, bottom=6.6, desc_pt=13)
notes(last(), "Recap the three topics: Pre-Production (1A to 1C), Production (2), Post-Production (3A and 3B). Ask each learner for the one change they will make to their next episode.")
rows(D, "Wrap-up", "Keep the Series Going After Class", [
    ("layers", "Finish the season", "Episodes 2 to 6 are already in your bible and in LahLah Drama. Produce one a week with the same five-part prompt and Prompt Log."),
    ("chart", "Publish, then read the curve", "Post Episode 1 with the AI label on. After 48 hours, find the steepest drop and change one thing in Episode 2."),
    ("shield", "Stay on the right side of rights", "Fictional people only, licensed music only, written consent for any real face or voice."),
    ("grad", "Take it to work", "The IMDA-TikTok Microdrama Programme supports Singapore media professionals. Bring your bible and your Episode 1 to that conversation.")], dark=True)
notes(last(), "Four next steps. The IMDA-TikTok programme was announced on 1 October 2026; check its current terms on imda.gov.sg.")

s = D.new(); header(D, s, "Learning Management System", "Courseware and Assessment on the LMS",
                    "Everything from this course stays available to you on the LMS, and your assessment answers are submitted there.")
for i, (ic, t, d) in enumerate([("download", "Download the courseware", "Slides PDF, Learner Guide and the lab folder for this course."),
                                ("pen", "Complete the assessment", "Write your answers in the papers provided, then upload both to the LMS with your pack, your clip and your episode."),
                                ("clipboard", "TRAQOM and attendance", "The TRAQOM QR code and the Assessment digital attendance are taken before you start.")]):
    x = 0.6 + i * 4.1; card(s, x, 2.6, 3.9, 2.6); icon(s, ic, x + 0.28, 2.85, 0.6)
    text(s, x + 0.28, 3.6, 3.4, 0.5, t, 17, INK, bold=True, font=SERIF, minpt=12)
    text(s, x + 0.28, 4.12, 3.4, 1.0, d, 13, MUTED, minpt=10)
lk = text(s, 0.6, 5.55, 12.1, 0.5, "https://lms-tms.tertiaryinfotech.com/", 22, TEAL, bold=True, font=SERIF, align="c", autofit=False)
lk.click_action.hyperlink.address = "https://lms-tms.tertiaryinfotech.com/"
notes(s, "Learners confirm they can sign in to the LMS before the assessment starts.")

mark("assess")
s = D.new(); header(D, s, "Assessment", "Final Assessment")
for i, (ic, t, d, dk) in enumerate([
        ("pen", "Written Exam (WA-SAQ)", "Short-answer questions on the micro drama format (LO1) and on analysing episode performance data (LO6). 60 minutes, open book, individual.", False),
        ("tool", "Practical Exam (PP)", "Three tasks, one for each topic: your Pre-Production Pack (Lab 3), your own prompt and the clip it made (Lab 4), "
                                        "and the edited, quality-checked episode (Lab 5). 60 minutes, individual.", True)]):
    x = 0.6 + i * 6.15; card(s, x, 1.95, 5.95, 3.4, fill=CHAR if dk else WHITE)
    icon(s, ic, x + 0.3, 2.25, 0.6)
    text(s, x + 1.05, 2.3, 4.7, 0.5, t, 19, WHITE if dk else INK, bold=True, font=SERIF)
    text(s, x + 0.35, 3.1, 5.3, 2.1, d, 14.5, SOFT if dk else MUTED, lh=1.25)
tip(D, s, "Take the Assessment digital attendance and submit your answers on the LMS at https://lms-tms.tertiaryinfotech.com/.", y=5.7)
notes(s, "Issue the Written Exam first, then the Practical Exam. Candidates open their own lab outputs for the Practical Exam.")
flow(D, "Assessment", "Assessment Flow", ASSESS_FLOW, sub="On assessment day, follow these five steps in order.")
notes(last(), "Repeat the five steps immediately before the papers are issued.")
s = D.new(dark=True); header(D, s, "Before you go", "Digital Attendance (Mandatory) and TRAQOM Survey")
card(s, 0.6, 1.95, 6.0, 4.3, fill=K.PANEL, shadow=False); icon(s, "phone", 0.9, 2.25, 0.6)
text(s, 1.65, 2.3, 4.7, 0.5, "Digital Attendance (mandatory)", 18, WHITE, bold=True, font=SERIF)
text(s, 0.95, 3.15, 5.4, 2.9, "Take the AM, PM and Assessment digital attendance: scan the SSG QR code shown by your trainer.\n\nMinimum 75% attendance is required for funding.", 15, SOFT, lh=1.25)
card(s, 6.85, 1.95, 5.85, 4.3, fill=K.PANEL, shadow=False); icon(s, "clipboard", 7.15, 2.25, 0.6)
text(s, 7.9, 2.3, 4.6, 0.5, "TRAQOM Survey (mandatory)", 18, WHITE, bold=True, font=SERIF)
text(s, 7.2, 3.15, 5.3, 2.9, "Scan the TRAQOM QR code on the LMS and complete the survey before you leave.\n\nYour feedback goes to SSG and to us.", 15, SOFT, lh=1.25)
notes(s, "Confirm every learner has taken the Assessment digital attendance and completed the TRAQOM survey.")
s = D.new(dark=True)
circle(s, 10.4, -1.6, 4.6, ACC); circle(s, 11.6, 4.3, 2.6, TEAL)
text(s, 0.9, 2.4, 10, 1.2, "Thank You!", 54, WHITE, bold=True, font=SERIF, autofit=False)
text(s, 0.9, 3.75, 10, 0.6, "Questions? We're here to help, during and after class.", 18, SOFT, autofit=False)
text(s, 0.9, 6.6, 11, 0.4, "enquiry@tertiaryinfotech.com   |   +65 6100 0613   |   www.tertiarycourses.com.sg", 13, K.DIM, autofit=False)
K.footer(D, s)
notes(s, "Thank the class. Remind them the courseware stays on the LMS.")

print(f"  internal links resolved: {V.resolve()}")
OUT = os.path.join(REPO, "courseware", f"{C.SHORT_TITLE}-{C.VERSION}.pptx")
D.save(OUT)
mark("end")
json.dump(MARK, open(os.path.join(HERE, "slide_map.json"), "w"), indent=1)
json.dump(SPEC_SLIDE, open(os.path.join(HERE, "spec_slides.json"), "w"), indent=1, ensure_ascii=False)

# PowerPoint Repair gate (wsq-slides hard rule): fix known faults in place, then the deck must check clean.
sys.path.insert(0, os.path.expanduser("~/.claude/skills/wsq-slides/scripts"))
try:
    import pptx_repair_check as PRC
    PRC.fix(OUT, OUT)
    left = PRC.check(zipfile.ZipFile(OUT))
    assert not left, f"PowerPoint Repair faults remain: {left}"
    print("  repair gate: clean")
except ModuleNotFoundError:
    print("  WARNING: pptx_repair_check.py not found; run it by hand before QA")
from pptx import Presentation
from statistics import mean
cnt = [len(sl.shapes) for sl in Presentation(OUT).slides]
print(f"Saved {OUT}  ({D.n} slides, mean {mean(cnt):.1f} shapes/slide; concept+demo slides per topic {N_CONCEPT})")
