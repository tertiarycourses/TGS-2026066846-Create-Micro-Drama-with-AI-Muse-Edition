"""
SINGLE SOURCE OF TRUTH for "Create Micro Drama with AI" (TGS-2026066846, CASL).

course_data.py (metadata, outcomes, schedule) + content_t1..t6.py (concept slides and
their Learner Guide text) + data_labs.py (six labs) + mock_data.py (the series pack)
drive the deck, Lesson Plan, Learner Guide, labs/ folder and the Lab Prompts page.

Source of the outcomes, topics, durations, methods and assessment modes:
course_application/CP_CASL_TIA_Create Micro Drama with AI V2.xlsx (Section 3).
"""

# ------------------------------------------------------------------ metadata
TITLE        = "Create Micro Drama with AI"
SHORT_TITLE  = "Create Micro Drama with AI - Muse Edition"   # used in output filenames
EDITION      = "Muse Edition"                         # Meta Muse replaces Claude + Higgsfield; TITLE, LOs and timings unchanged
COURSE_CODE  = "TGS-2026066846"
COURSE_TYPE  = "CASL"                                 # TGS- code: built to the WSQ house standard, no SoA, LO-mapped
VERSION      = "v3.0"                                 # Muse Edition (the default edition); same content as the main course v4.0
VERSION_DATE = "25 December 2026"
ORG          = "Tertiary Infotech Academy Pte Ltd"
UEN          = "UEN: 201200696W"
TRAINER      = "Dr. Alfred Ang"
DAYS         = 2
REPO_NAME    = "TGS-2026066846-Create-Micro-Drama-with-AI-Muse-Edition"
REPO_URL     = "https://github.com/tertiarycourses/" + REPO_NAME
PROMPTS_URL  = "https://tertiarycourses.github.io/" + REPO_NAME + "/prompts/"
COURSE_URL   = "https://www.tertiarycourses.com.sg/"
# The two free course apps (public GitHub releases; the links always serve the newest version)
GET_DRAMA_PAGE = "https://github.com/alfredang/LahLahDrama"
GET_VIDEO_PAGE = "https://github.com/alfredang/LahLahVideo"
GET_DRAMA = GET_DRAMA_PAGE + "/releases/latest/download/"
GET_VIDEO = GET_VIDEO_PAGE + "/releases/latest/download/"
UNIQUE_SKILLS = ["Narrative Design", "Immersive Video Editing"]
SCENARIO     = ("The Kueh Heiress: a six-episode vertical micro drama for Ondeh Days, a fictional heritage kueh "
                "shop in Joo Chiat. You are the showrunner; you write, generate and edit Episode 1")
SERIES       = "The Kueh Heiress"
BRAND        = "Ondeh Days"

# ------------------------------------------------------------------ outcomes (Course Proposal, Section 3B, word for word)
LEARNING_OUTCOMES = [
    "LO1: Explain micro drama formats, audience viewing behaviour and the platform conventions that shape short vertical serialised content.",
    "LO2: Conceptualise and construct narrative structures, characters and story arcs suited to short serialised episodes.",
    "LO3: Develop episode scripts and shot plans that sustain a story arc across a series and deliver a hook, turn and cliffhanger within each episode.",
    "LO4: Create prompts to generate video, image and audio assets with AI tools, and refine them until each asset matches the script and the intended look.",
    "LO5: Apply immersive video editing techniques to assemble footage, sound and effects into coherent vertical episodes with controlled pace and continuity.",
    "LO6: Analyse episode performance data across retention, completion and engagement, and determine the changes required for the next episode or series.",
]
LO_SHORT = ["Explain the format", "Construct the story", "Script and plan shots", "Prompt the assets", "Edit the episode", "Analyse and decide"]
LO_ICON  = ["phone", "book", "pen", "wand", "film", "chart"]
LO_ASSESSED = ["Written Exam", "Practical Exam", "Practical Exam", "Practical Exam", "Practical Exam", "Written Exam"]

# ------------------------------------------------------------------ topics (CP Section 3B: one unit per LO; taught as the parts of three topics, see STAGES)
TOPICS = [
 dict(num=1, day=1, lo="LO1", title="The Micro Drama Format", short="The format", icon="phone",
      pitch="Eleven billion dollars of one-minute stories. Learn the rules of the format before you break one.",
      items=["What micro drama is and how it differs from short-form content and traditional drama",
             "Episode length, series structure and release cadence",
             "Vertical framing and how it changes composition",
             "Audience viewing behaviour: the first three seconds, retention and drop-off",
             "Platform conventions, subtitling norms and discovery mechanics"]),
 dict(num=2, day=1, lo="LO2", title="Narrative Structure and Character", short="Story and character", icon="book",
      pitch="Hook, build-up, escalation, cliffhanger: the four moves that make a stranger press 'next episode'.",
      items=["Conceptualising a premise that sustains a series",
             "Story arc across a series and within a single episode",
             "Character design: want, obstacle and flaw in very little screen time",
             "Conflict, stakes and escalation across episodes",
             "Constructing the hook, the turn and the cliffhanger"]),
 dict(num=3, day=1, lo="LO3", title="Scripting and Shot Planning", short="Script and shots", icon="pen",
      pitch="A picture takes seconds, a clip takes minutes. Plan every angle, every face and every prompt before you film.",
      items=["Writing dialogue that carries story at speed",
             "Episode beat sheets and scene breakdowns",
             "Shot lists and storyboards for vertical framing",
             "Planning coverage: what must be generated and what can be implied",
             "Writing to what AI tools can and cannot produce",
             "The character set, the location set and one prompt for every shot"]),
 dict(num=4, day=2, lo="LO4", title="Generating Assets with AI", short="AI assets", icon="wand",
      pitch="One prompt, one shot, one clip. The faces and the places were decided yesterday, so today you only film.",
      items=["Prompting for video: shot type, subject, action, lighting and style",
             "Prompting for images, backplates and character consistency across shots",
             "Generating voice, dialogue and sound with AI tools",
             "Refining prompts until an asset matches the script",
             "Rights, likeness and disclosure considerations for AI-generated content"]),
 dict(num=5, day=2, lo="LO5", title="Immersive Editing for Vertical Episodes", short="Immersive editing", icon="film",
      pitch="Separate clips become one episode when the cuts, the sound and the look agree.",
      items=["Assembly editing: building the episode from generated assets",
             "Pace, rhythm and cutting to sustain retention",
             "Continuity across shots generated separately",
             "Sound design, music and dialogue mixing",
             "Colour, effects and titling for a coherent vertical look"]),
 dict(num=6, day=2, lo="LO6", title="Publishing and Performance Analysis", short="Publish and analyse", icon="chart",
      pitch="Covers that win the tap, a trailer that sells the series, and the numbers that rewrite Episode 4.",
      items=["Export settings and platform delivery requirements",
             "Titles, thumbnails, captions and hooks",
             "Retention curves, completion rate and engagement metrics",
             "Reading where an audience dropped off and why",
             "Determining what to change in the next episode or series"]),
]
# ------------------------------------------------------------------ the three topics (course owner, 25 Dec 2026)
# The course is taught as three topics that follow a real production. The six content units above are their parts:
# every CP topic item and every LO is still taught, in the same order.
STAGES = [
 dict(num=1, key="s1", title="Pre-Production", units=[1, 2, 3], day=1, minutes=420, software="LahLah Drama", icon="book",
      los="LO1, LO2, LO3 (and the prompt part of LO4)",
      pitch="Decide everything on paper. Leave with a prompt for every shot, a character set and a location set.",
      outcome="The Pre-Production Pack: one prompt for every shot, the character set and the location set"),
 dict(num=2, key="s2", title="Production", units=[4], day=2, minutes=140, software="Meta Muse (default), Higgsfield or ChatGPT", icon="wand",
      los="LO4",
      pitch="Turn each prompt into a clip. Attach the character set and the location set, judge the result, change one thing.",
      outcome="One accepted clip for every shot, with a Prompt Log"),
 dict(num=3, key="s3", title="Post-Production", units=[5, 6], day=2, minutes=280, software="LahLah Video", icon="film",
      los="LO5, LO6",
      pitch="Stitch the shots, cut to the beat, check the quality, then publish and read the numbers.",
      outcome="A finished episode that passes the quality check, ready to publish, and three changes for the next one"),
]
UNIT_LABEL = {1: "1A", 2: "1B", 3: "1C", 4: "2", 5: "3A", 6: "3B"}
def stage_of(n): return next(s for s in STAGES if n in s["units"])
for _tp in TOPICS:
    _tp["stage"] = stage_of(_tp["num"]); _tp["label"] = UNIT_LABEL[_tp["num"]]
def kicker(n): return f"Topic {UNIT_LABEL[n]} · {stage_of(n)['title']} · {TOPICS[n - 1]['lo']}"
def unit_name(n):
    """'Topic 1A · Pre-Production: The Micro Drama Format'"""
    s = stage_of(n); return f"Topic {UNIT_LABEL[n]} · {s['title']}: {TOPICS[n - 1]['title']}"
DAY_THEMES = {1: "Topic 1, Pre-Production: format, story, script, shots, character set, location set and prompts (Labs 1 to 3)",
              2: "Topic 2, Production (Lab 4) and Topic 3, Post-Production (Labs 5 and 6), then assessment"}
DAY_HOURS = {1: ("9:00 AM", "5:00 PM"), 2: ("9:00 AM", "7:00 PM")}

# ------------------------------------------------------------------ instructional methods (CP Section 3C: minutes per day)
METHODS = {"IP": "Interactive presentation", "DM": "Demonstrations / Modelling", "DP": "Drill and Practice", "DI": "Discussions"}
METHOD_MIN_PER_DAY = {"IP": 140, "DM": 110, "DP": 100, "DI": 70}      # = 420 instructional minutes a day
MODE_OF_TRAINING = "Classroom Facilitated Training"

# ------------------------------------------------------------------ schedule
# Three topics: Pre-Production 420 minutes (Day 1), Production 140 and Post-Production 280 (Day 2). The six parts are taught in
# two segments each; Topic 1C runs longer because it ends with the whole Pre-Production Pack. Two 15-minute session breaks and a
# 30-minute lunch a day, and 2 x 60 minutes of assessment on Day 2. Inside each topic the minutes per
# method are chosen so that every day totals IP 140, DM 110, DP 100, DI 70 (asserted below).
# Pattern per topic: segment 1 = IP, DI, DM; segment 2 = IP, DM, DP (the lab), DI (peer critique).
_SPLIT = {  # topic: (seg1 IP, DI, DM), (seg2 IP, DM, DP, DI)
    1: ((35, 15, 20), (10, 10, 25, 5)),    # 120 minutes
    2: ((30, 10, 20), (15, 15, 30, 10)),   # 130 minutes
    3: ((30, 15, 25), (20, 20, 45, 15)),   # 170 minutes
    4: ((30, 10, 30), (15, 10, 35, 10)),
    5: ((30, 15, 25), (15, 10, 35, 10)),
    6: ((35, 15, 20), (15, 15, 30, 10)),
}
# What each row covers (topic -> seven row texts, in order)
_ROWS = {
 1: ["Course introduction and learning outcomes. What micro drama is and how it differs from short-form content and traditional drama; episode length, series structure and release cadence; the twelve genres and what each one promises",
     "Which episodes would you keep watching? Class compares two series openers and names the moment attention is won or lost",
     "Guided viewing: the trainer pauses a micro drama episode at the hook, the turn and the cliffhanger and maps them on the Format Sheet; then a first look at The Last Cup in LahLah Drama",
     "Vertical framing and how it changes composition; the first three seconds, retention and drop-off; platform conventions, subtitling norms and discovery mechanics",
     "The trainer fills in a Format Sheet for The Kueh Heiress: episode length, count, cadence, safe zones and caption rules; prompt demonstration: one opening told in two genres",
     "Lab 1: Format teardown. Tear down one episode, complete the Format Sheet for The Kueh Heiress, then write your own prompt for one opening in two genres",
     "Lab 1 debrief: which convention surprised you, and which will you break on purpose?"],
 2: ["Conceptualising a premise that sustains a series: genre, winning tropes and the four-part logline; story arc across a series and within a single episode; the four-part spine: hook, build-up, escalation, cliffhanger",
     "Would this premise survive six episodes? Class stress-tests three loglines",
     "The trainer turns the Ondeh Days brief into a logline, a character sheet (want, obstacle, flaw) and a six-episode arc with an AI writing partner, then brings the bible into LahLah Drama",
     "Conflict, stakes and escalation across episodes; constructing the hook, the turn and the cliffhanger; the five story rules; good practice for episodes; every cliffhanger is the next hook; character signature details and voice cards",
     "The trainer rewrites one weak cliffhanger three ways and checks the arc with arc_check.py; prompt demonstration: three honest endings",
     "Lab 2: Series bible. Build the logline, characters and six-episode arc for The Kueh Heiress in LahLah Drama, then write your own prompt for a stronger ending (part of the Pre-Production Pack)",
     "Lab 2 debrief: peer critique of two series bibles. Where does the cliffhanger frustrate instead of pull?"],
 3: ["Series, episode, scene, shot and prompt: what each level decides; writing dialogue that carries story at speed; episode beat sheets and scene breakdowns",
     "Read-aloud test: which line can go? Class cuts an 85-word scene to 45 words",
     "The trainer turns the Episode 1 arc row into a timed beat sheet and a vertical shot list, marking each shot generate or imply, on the Scripts and Shots pages of LahLah Drama",
     "Shot lists and storyboards for vertical framing; planning coverage; writing to what AI tools can and cannot produce; prompting for video in five parts: shot type, subject, action, lighting and style; prompting for images: the character set and the location set that keep every shot the same",
     "The trainer finishes the pre-production of The Last Cup in LahLah Drama: one character sheet, one empty location, then one clear prompt for every shot; the Pre-Production check",
     "Lab 3: The Pre-Production Pack. Write the Episode 1 script and shot list, make the character set and the location set, and leave LahLah Drama with one prompt for every shot (PP Task 1 evidence)",
     "Lab 3 debrief and Day 1 recap: swap packs. Could your partner film your episode from the pack alone?"],
 4: ["Review of Day 1. From pack to picture: how the prompt, the character set and the location set go into the video tool together; choosing the tool: Muse (default), Higgsfield or ChatGPT",
     "Where does AI video break the illusion? Class ranks four flaws by what a viewer will forgive",
     "The trainer takes the prompts from LahLah Drama into Muse, attaches the character set and the location set, generates Shot 1, and logs each refinement in the Prompt Log",
     "Generating voice, dialogue and sound; cinematic prompting and the Muse workflow (Muse Image, Muse Video, Muse voices); refining prompts until an asset matches the script; rights, likeness and disclosure",
     "The trainer generates one voice line and a room tone, fills in the disclosure row, and puts the finished clips back into LahLah Drama",
     "Lab 4: Film the shots. Turn the prompts, the character set and the location set into clips, refine one shot, make the voices, then one shot from a prompt you write yourself, with a Prompt Log (PP Task 2 evidence)",
     "Lab 4 debrief: show your worst first result and the change that fixed it"],
 5: ["Assembly editing: building the episode from generated assets; pace, rhythm and cutting to sustain retention",
     "Same shots, two cuts: which one holds you? Class compares a slow cut and a tight cut",
     "The trainer sends Episode 1 from LahLah Drama to LahLah Video with one button: rough cut, trim to the beat sheet, fix one continuity break",
     "Continuity across shots generated separately; sound design, music and dialogue mixing; colour, cinematic effects (freeze-frame cliffhanger, flashback flash, name cards) and titling; editing in LahLah Video, CapCut or entirely in Muse",
     "The trainer adds captions inside the safe zone, balances dialogue against music, runs the quality check and exports the episode; prompt demonstration: a cutaway that hides a join",
     "Lab 5: Edit Episode 1. Stitch the shots, cut to the beat, fix continuity, add a cutaway from your own prompt, mix sound, caption, run the quality check and export (PP Task 3 evidence)",
     "Lab 5 debrief: screening and peer critique of two rough cuts"],
 6: ["Finishing the series in LahLah Video: episodes in one video or a playlist, a cover, text and end credits; export to YouTube, TikTok, Instagram or an MP4; platform delivery requirements; titles, covers and trailers, captions and hooks; free-teaser and paid-episode monetisation; retention curves, completion rate and engagement metrics",
     "What does this retention curve say about structure? Class reads two curves",
     "The trainer reads the Episode 1 to 3 analytics pack with retention_report.py and marks each drop on the beat sheet",
     "Reading where an audience dropped off and why; determining what to change in the next episode or series",
     "The trainer turns three findings into a Change Plan: one structural, one scripting and one editing change; prompt demonstration: a cover that wins the tap",
     "Lab 6: Publish and analyse. Write the publishing pack, make a cover from your own prompt, read the analytics and decide the changes for Episode 4",
     "Lab 6 debrief and course recap: one change each learner will make to the next episode"],
}
_METHOD_ORDER = [("IP", "DI", "DM"), ("IP", "DM", "DP", "DI")]

def _t(mins):
    """minutes since midnight -> '9:00 AM'"""
    h, m = divmod(mins, 60); ap = "AM" if h < 12 else "PM"; h12 = h if h <= 12 else h - 12
    return f"{h12}:{m:02d} {ap}"

def _build_schedule():
    """rows: (start, end, minutes, kind, text, topic, method)  kind: topic/demo/lab/discuss/break/lunch/assess"""
    kindof = {"IP": "topic", "DM": "demo", "DP": "lab", "DI": "discuss"}
    out = {}
    plan = {1: [(1, 0), "break", (1, 1), (2, 0), "lunch", (2, 1), (3, 0), "break", (3, 1)],
            2: [(4, 0), "break", (4, 1), (5, 0), "lunch", (5, 1), "break", (6, 0), (6, 1), "wa", "pp"]}
    for day, items in plan.items():
        now = 9 * 60; rows = []
        for it in items:
            if it == "break":
                rows.append((_t(now), _t(now + 15), 15, "break", "Break (session break)", 0, "")); now += 15
            elif it == "lunch":
                rows.append((_t(now), _t(now + 30), 30, "lunch", "Lunch break", 0, "")); now += 30
            elif it == "wa":
                rows.append((_t(now), _t(now + 60), 60, "assess", ASSESSMENT["written"], 0, "Written Exam")); now += 60
            elif it == "pp":
                rows.append((_t(now), _t(now + 60), 60, "assess", ASSESSMENT["practical"], 0, "Practical Exam")); now += 60
            else:
                tn, seg = it
                texts = _ROWS[tn][:3] if seg == 0 else _ROWS[tn][3:]
                for meth, mins, text in zip(_METHOD_ORDER[seg], _SPLIT[tn][seg], texts):
                    rows.append((_t(now), _t(now + mins), mins, kindof[meth], text, tn, meth)); now += mins
        out[day] = rows
    return out

ASSESSMENT = dict(
    written="Written Exam: Written Assessment, Short Answer Questions (WA-SAQ). 60 minutes, individual, open book. Evidences LO1 and LO6.",
    practical="Practical Exam: Practical Performance Assessment (PP). 60 minutes, individual. Evidences LO2, LO3, LO4 and LO5.",
    ratio="1 assessor to 20 candidates",
    note="A minimum of 75% attendance is required to be eligible for assessment and funding.",
    wa_los=["LO1", "LO6"], pp_los=["LO2, LO3", "LO4", "LO5"],      # one Practical Exam task for each topic (course owner, 25 Dec 2026)
)
SCHEDULE = _build_schedule()

# ------------------------------------------------------------------ checks against the Course Proposal
for _d in (1, 2):
    _m = {k: sum(r[2] for r in SCHEDULE[_d] if r[6] == k) for k in METHODS}
    assert _m == METHOD_MIN_PER_DAY, (_d, _m)
    assert sum(r[2] for r in SCHEDULE[_d] if r[3] in ("break", "lunch")) == 60
for _tp in TOPICS: _tp["minutes"] = sum(r[2] for d in SCHEDULE for r in SCHEDULE[d] if r[5] == _tp["num"])
for _s in STAGES: assert sum(TOPICS[u - 1]["minutes"] for u in _s["units"]) == _s["minutes"], _s["title"]
assert sum(r[2] for d in SCHEDULE for r in SCHEDULE[d] if r[3] not in ("break", "lunch")) == 960   # CP Section 3, cell B4
assert SCHEDULE[1][-1][1] == "5:00 PM" and SCHEDULE[2][-1][1] == "7:00 PM"

def segments(day):
    """Topic segments, breaks and assessment (for the deck's LP slide)."""
    rows = []; cur = None
    for a, b, m, kind, text, tn, meth in SCHEDULE[day]:
        if tn:
            if cur and cur["tn"] == tn and meth != "IP":   # every segment opens with a presentation
                cur["end"] = b; cur["mins"] += m
            else:
                cur = dict(start=a, end=b, mins=m, tn=tn, kind="topic"); rows.append(cur)
        else:
            cur = None; rows.append(dict(start=a, end=b, mins=m, tn=0, kind=kind, text=text))
    return rows

# ------------------------------------------------------------------ training resources (CP Section 4)
VENUE = "12 Woodlands Square, #07-85/86/87 Woods Square Tower 1, Singapore 737715"
RESOURCES = ["Trainer's computer", "LCD projector", "Screen", "Whiteboard", "Coloured markers for each table",
             "Classroom seating arranged to allow paired and small-group practice"]
LEARNER_KIT = ["Your own laptop (Windows or macOS) with Chrome or Edge", "Headphones for the sound mix",
               "A Meta Muse account (muse.ai, the app or WhatsApp; 18 and over; free plan with a weekly limit) for writing, pictures, video and voices",
               "LahLah Drama and LahLah Video, both free, installed before Day 1 (links in the Learner Guide)"]

# ------------------------------------------------------------------ sources cited in the deck and Learner Guide (checked 20 Nov to 24 Dec 2026)
SOURCES = {
 "digitali": ("Digital i, 'Romance, betrayal, revenge: who's watching microdramas on YouTube?', 9 Dec 2026",
              "https://www.digital-i.com/insight-articles/romance-betrayal-revenge-whos-watching-microdramas-on-youtube"),
 "forrester": ("Forrester, 'Microdramas: three surprisingly wrong stereotypes', 3 Sep 2026",
               "https://www.forrester.com/blogs/microdramas-three-surprisingly-wrong-stereotypes/"),
 "lldrama": ("LahLah Drama, the free course planning app (Tertiary Infotech Academy)", GET_DRAMA_PAGE),
 "llvideo": ("LahLah Video, the free course editor (Tertiary Infotech Academy)", GET_VIDEO_PAGE),
 "omdia": ("Omdia at Content Americas, reported by Variety, 20 Jan 2026",
           "https://variety.com/2026/tv/global/microdramas-online-video-growth-global-media-omdia-1236635447/"),
 "imda": ("IMDA-TikTok Microdrama Programme, IMDA press release, 1 Oct 2026",
          "https://www.imda.gov.sg/resources/press-releases-factsheets-and-speeches/imda-tiktok-microdrama-programme"),
 "yt_shorts": ("YouTube Help: Upload YouTube Shorts", "https://support.google.com/youtube/answer/12779649"),
 "yt_ai": ("YouTube Help: Disclosing use of GenAI content", "https://support.google.com/youtube/answer/14328491"),
 "tiktok_ai": ("TikTok Support: AI-generated content", "https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content"),
 "adjust": ("Adjust mobile app trends report with Sensor Tower data, reported by PPC Land, 23 Jun 2026",
            "https://ppc.land/reelshort-beats-netflix-daily-time-with-short-drama-installs-up-913-in-latam/"),
 "dataeye": ("DataEye data reported by 36Kr, 2026", "https://eu.36kr.com/en/p/4033847265548165"),
 "vpland": ("VP Land, 'Plot Party's Sophia Xing breaks down the AI workflows reshaping the $20B microdrama industry', 4 Aug 2026",
            "https://www.vp-land.com/stories/plot-partys-sophia-xing-breaks-down-the-ai-workflows-reshaping-the-20b-microdrama-industry"),
 "crocs": ("The Wall Street Journal, citing Crocs, 18 Mar 2026 (Dow Jones Newswires copy)", "https://www.itiger.com/hans/news/2620231125"),
 "tiktok_series": ("TikTok Newsroom, TikTok Series, 26 Jun 2023; check current terms", "https://newsroom.tiktok.com/series?lang=en-ZA"),
 "yt_ypp": ("YouTube Help: YouTube Partner Program overview and eligibility", "https://support.google.com/youtube/answer/72851"),
 "muse": ("Meta, Muse product page and FAQ, checked 28 Nov 2026", "https://ai.meta.com/muse/"),
 "muse_media": ("Meta Superintelligence Labs, 'Introducing Muse Image and Muse Video', 7 Jul 2026", "https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/"),
 "muse_sg": ("Meta Platforms launches personal AI agent Muse in Singapore, MarketScreener (company release), 28 Oct 2026", "https://au.marketscreener.com/news/meta-platforms-launches-personal-ai-agent-muse-in-singapore-ce785cd2d98df321"),
 "muse_test": ("Course test in Meta Muse (free plan, Singapore), 28 Nov 2026", "https://muse.ai/"),
}

# ------------------------------------------------------------------ live polls (alfredang.github.io/livepoll, Firebase livepoll-app). Created by
# courseware/.claude/scripts/livepoll_rooms.py from content_tN.POLL / RECAP word for word; --reset before every class.
LIVEPOLL_URL = "https://alfredang.github.io/livepoll/"
LIVE_POLLS = {1: "266834", 2: "853999", 3: "947890", 4: "541561", 5: "886001", 6: "522440"}   # created 28 Nov 2026
LIVE_RECAP = {1: "331658", 2: "338646", 3: "139961", 4: "105360", 5: "934786", 6: "122876"}
