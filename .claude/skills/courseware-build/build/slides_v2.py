"""v2.0 components (28 Nov 2026): the pitch-style building blocks of the reference deck
"Business Innovation with Agentic AI and AI Agents" (TGS-2023037472, slides_v53.py / slides_bi.py), ported to this
course, plus diagrams drawn for micro drama: the three-panel character sheet, camera angles, the app cover grid,
the episode chain (cliffhanger -> next hook) and the money ladder.

Interactivity lives in the PowerPoint itself: internal hyperlinks (course map, knowledge-check answers) are registered
while the deck is built and resolved just before save (forward references)."""
import os
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import ccdeck as K
from ccdeck import (header, card, text, rich, icon, line, circle, box, picture, footer, tip,
                    ACC, ACC_D, TEAL, PLUM, OLIVE, CHAR, PANEL, WHITE, INK, MUTED, SOFT, LIGHT, SERIF, MONO, DIM)

GOOD = "3A7D7B"
SKIN = "E3BE9F"; HAIR = "1F1B18"; SHIRT = "B9D0E6"; TROUSER = "3B3A40"; SHOE = "2A2623"; SILVER = "C8CCD2"; GREYBG = "B8B6B1"

# ------------------------------------------------------------------ internal links
ANCHORS, PENDING = {}, []
def anchor(key, s): ANCHORS[key] = s; return s
def link(shape, key): PENDING.append((shape, key)); return shape
def resolve():
    missing = sorted({k for _, k in PENDING if k not in ANCHORS})
    assert not missing, f"unresolved slide links: {missing}"
    for sh, k in PENDING: sh.click_action.target_slide = ANCHORS[k]
    return len(PENDING)

def button(s, x, y, w, h, label, key=None, fill=ACC, color=WHITE, size=12, url=None, bold=True, line_=None):
    """A clickable shape whose whole area is the link (text sits inside the shape, so a click anywhere works)."""
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.18
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
    if line_: sh.line.color.rgb = RGBColor.from_string(line_); sh.line.width = Pt(1.25)
    else: sh.line.fill.background()
    sh.shadow.inherit = False
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.08); tf.margin_top = tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label; r.font.size = Pt(size); r.font.bold = bold; r.font.name = K.SANS
    r.font.color.rgb = RGBColor.from_string(color)
    if key: link(sh, key)
    if url: sh.click_action.hyperlink.address = url
    return sh

def map_button(D, s, x=10.95, y=0.36):
    return button(s, x, y, 1.75, 0.36, "◀  Course map", "map", fill=PANEL if D.dark else WHITE,
                  color=SOFT if D.dark else INK, size=10.5, line_=None if D.dark else K.RULE)

# ------------------------------------------------------------------ navigation
def topic_open(D, C, tp, lab):
    """Topic divider: big title, one-line pitch, the topic's LO in full, the CP topic items on the right."""
    s = D.new(dark=True)
    circle(s, -1.7, 5.2, 4.2, ACC)
    text(s, 0.9, 0.9, 7.6, 0.45, f"TOPIC {tp['label']}  ·  {tp['stage']['title'].upper()}  ·  {tp['minutes']} MINUTES", 12.5, ACC, bold=True, autofit=False)
    text(s, 0.85, 1.45, 7.9, 2.0, tp["title"], 36, WHITE, bold=True, font=SERIF, cw=0.52, lh=1.04)
    text(s, 0.9, 3.5, 7.7, 1.0, tp["pitch"], 19, SOFT, font=SERIF, lh=1.1, minpt=13)
    card(s, 0.9, 4.75, 7.6, 1.85, fill=PANEL, shadow=False)
    lo = C.LEARNING_OUTCOMES[tp["num"] - 1]
    text(s, 1.15, 4.88, 7.1, 0.32, f"LEARNING OUTCOME {tp['num']}   ·   {lab['label'].upper()}: {lab['short'].upper()}   ·   "
         f"{C.LO_ASSESSED[tp['num'] - 1].upper()}", 11, ACC, bold=True, autofit=False)
    text(s, 1.15, 5.22, 7.1, 1.3, lo.split(": ", 1)[1], 15, WHITE, minpt=11, lh=1.1)
    n = len(tp["items"]); rowh = 0.82; ph = 0.4 + n * rowh; py = max(0.55, (7.5 - ph) / 2 - 0.1)
    card(s, 8.95, py, 3.85, ph, fill=PANEL, shadow=False)
    for i, it in enumerate(tp["items"]):
        yy = py + 0.22 + i * rowh
        text(s, 9.15, yy, 0.45, 0.42, str(i + 1), 17, ACC, bold=True, font=SERIF, autofit=False)
        text(s, 9.6, yy, 3.05, rowh - 0.04, it, 12.5, LIGHT, minpt=9.5, lh=1.05)
    text(s, 6.4, 7.08, 6.4, 0.3, f"© Tertiary Infotech Academy Pte Ltd  ·  {D.code}", 9, K.FOOT, align="r", autofit=False)
    anchor(f"t{tp['num']}", s); map_button(D, s, y=0.3)
    return s

def stage_open(D, C, st, LABS):
    """Topic divider (three topics): the stage number and name, its software, what leaves the stage, and a button for every part."""
    s = D.new(dark=True)
    circle(s, 10.6, -1.9, 4.6, ACC)
    text(s, 0.75, 0.42, 7.0, 0.4, f"TOPIC {st['num']} OF 3  ·  DAY {st['day']}  ·  {st['minutes']} MINUTES", 14, ACC, bold=True, autofit=False)
    text(s, 0.7, 0.85, 9.6, 1.15, st["title"], 60, WHITE, bold=True, font=SERIF, autofit=False)
    text(s, 0.75, 2.08, 9.4, 0.85, st["pitch"], 20, SOFT, font=SERIF, lh=1.1, minpt=14)
    card(s, 0.75, 3.1, 5.85, 1.62, fill=PANEL, shadow=False); icon(s, st["icon"], 1.0, 3.36, 0.62)
    text(s, 1.85, 3.28, 4.6, 0.3, "SOFTWARE", 11, ACC, bold=True, autofit=False)
    text(s, 1.85, 3.58, 4.6, 0.95, st["software"], 22, WHITE, bold=True, font=SERIF, minpt=13, lh=1.05)
    card(s, 6.8, 3.1, 5.9, 1.62, fill=PANEL, shadow=False); icon(s, "flag", 7.05, 3.36, 0.62, fill=TEAL)
    text(s, 7.9, 3.28, 4.65, 0.3, "YOU LEAVE WITH", 11, ACC, bold=True, autofit=False)
    text(s, 7.9, 3.58, 4.65, 1.05, st["outcome"], 16.5, WHITE, font=SERIF, minpt=11, lh=1.08)
    k = len(st["units"]); gap = 0.2; w = (11.95 - gap * (k - 1)) / k
    for i, u in enumerate(st["units"]):
        tp, L = C.TOPICS[u - 1], LABS[u - 1]; x = 0.75 + i * (w + gap)
        button(s, x, 4.98, w, 1.72, "", f"t{u}", fill="E8E5DE")
        text(s, x + 0.2, 5.1, w - 0.4, 0.28, f"{'PART ' + tp['label'] if k > 1 else 'TOPIC 2'}  ·  {tp['lo']}  ·  {tp['minutes']} MIN", 11, K.ACC_D, bold=True, autofit=False)
        text(s, x + 0.2, 5.4, w - 0.4, 0.62, tp["title"], 17, INK, bold=True, font=SERIF, minpt=11, lh=1.02)
        text(s, x + 0.2, 6.1, w - 0.4, 0.48, f"▶  {L['label']}: {L['short']} · {L['minutes']} min", 12.5, TEAL, bold=True, minpt=9.5)
    text(s, 6.4, 7.08, 6.4, 0.3, f"© Tertiary Infotech Academy Pte Ltd  ·  {D.code}", 9, K.FOOT, align="r", autofit=False)
    anchor(st["key"], s); map_button(D, s, y=0.42)
    return s

def course_map(D, C, LABS):
    """Clickable course map: three topic columns; every part is a link to its opener, every opener links back here."""
    s = anchor("map", D.new()); header(D, s, "Course map · click a topic or a part to jump to it", "Three Topics: Pre-Production, Production, Post-Production",
                                       "Plan it, film it, finish it. One series, The Kueh Heiress, runs through all six labs.")
    for i, st in enumerate(C.STAGES):
        x = 0.6 + i * 4.1; dk = i == 1
        sh = button(s, x, 2.4, 3.9, 1.72, "", st["key"], fill=CHAR)
        circle(s, x + 0.2, 2.56, 0.66, ACC)
        text(s, x + 0.2, 2.56, 0.66, 0.66, str(st["num"]), 24, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, x + 1.0, 2.5, 2.8, 0.28, f"TOPIC {st['num']}  ·  DAY {st['day']}  ·  {st['minutes']} MIN", 10.5, ACC, bold=True, autofit=False)
        text(s, x + 1.0, 2.76, 2.85, 0.5, st["title"], 22, WHITE, bold=True, font=SERIF, minpt=16)
        text(s, x + 0.2, 3.36, 3.55, 0.66, st["software"], 13, SOFT, minpt=10, lh=1.05)
        for j, u in enumerate(st["units"]):
            tp, L = C.TOPICS[u - 1], LABS[u - 1]; y = 4.24 + j * 0.86
            button(s, x, y, 3.9, 0.78, "", f"t{u}", fill=WHITE, line_=K.RULE)
            text(s, x + 0.15, y + 0.07, 0.6, 0.62, tp["label"], 18, ACC, bold=True, font=SERIF, anchor="m", autofit=False)
            text(s, x + 0.75, y + 0.06, 3.05, 0.38, tp["title"], 12.5, INK, bold=True, font=SERIF, minpt=9.5)
            text(s, x + 0.75, y + 0.44, 3.05, 0.28, f"{tp['lo']} · {L['label']}: {L['short']}", 10, TEAL, bold=True, minpt=8.5)
        if len(st["units"]) == 1:
            text(s, x + 0.1, 5.16, 3.7, 1.5, "The prompts, the character set and the location set from Topic 1 go in. Clips named shot by shot come out.", 13, MUTED, font=SERIF, lh=1.12, minpt=10)
    return s

# ------------------------------------------------------------------ attention and interaction
def quote(D, q, who=None, kicker="One line to remember", note=None, src=None):
    """A one-line quote, big serif type on charcoal. who=None marks a course maxim (no attribution invented)."""
    s = D.new(dark=True)
    circle(s, 11.2, -1.6, 3.6, ACC)
    text(s, 1.2, 1.25, 10.5, 0.4, kicker.upper(), 13, ACC, bold=True, autofit=False)
    text(s, 0.95, 1.55, 1.2, 1.3, "“", 110, ACC, bold=True, font=SERIF, autofit=False)
    text(s, 1.95, 2.25, 9.9, 2.7, q, 36, WHITE, bold=True, font=SERIF, cw=0.5, lh=1.08, minpt=20, anchor="m")
    text(s, 1.95, 5.15, 9.9, 0.5, f"— {who}" if who else "— Course maxim", 18, SOFT, font=SERIF, autofit=False)
    if src: text(s, 1.95, 5.65, 9.9, 0.3, src, 10, DIM, autofit=False)
    footer(D, s)
    if note: s.notes_slide.notes_text_frame.text = note
    return s

def poll(D, kicker, question, options, how="Raise 1, 2, 3 or 4 fingers. Your trainer reads the room, then reveals the point."):
    """Room poll: one question, four answers, instant show of hands."""
    s = D.new(dark=True); header(D, s, kicker + " · Room poll", question)
    for i, opt in enumerate(options):
        r, c = divmod(i, 2); x = 0.6 + c * 6.1; y = 2.3 + r * 1.75
        card(s, x, y, 5.95, 1.55, fill=PANEL, shadow=False)
        circle(s, x + 0.3, y + 0.33, 0.9, ACC)
        text(s, x + 0.3, y + 0.33, 0.9, 0.9, "ABCD"[i], 30, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, x + 1.45, y + 0.15, 4.3, 1.25, opt, 20, WHITE, font=SERIF, anchor="m", minpt=13)
    icon(s, "users", 0.6, 5.98, 0.58, fill=TEAL)
    text(s, 1.35, 6.0, 11.3, 0.55, how, 16, SOFT, anchor="m", minpt=12)
    return s

def live_poll(D, topic, kicker, question, code, base, label="Live poll", notes=None):
    """Live poll on alfredang.github.io/livepoll (reference deck v58/v59): question left with an 'Open the Poll Result' button
    (?results=<code>) and the room code; right, the code over a QR that opens the vote (?join=<code>)."""
    import io, qrcode
    join, results = f"{base}?join={code}", f"{base}?results={code}"
    s = D.new(dark=True)
    text(s, 0.65, 0.46, 7.0, 0.36, f"{topic} · {label}".upper(), 14, ACC, bold=True, autofit=False)
    text(s, 0.65, 1.26, 7.0, 1.9, question, 30, WHITE, bold=True, font=SERIF, anchor="m", minpt=20, cw=0.52, lh=1.05)
    text(s, 0.69, 3.35, 6.7, 0.55, "Scan to vote. Open results to see the live tally.", 20, "E8E5DE", autofit=False)
    button(s, 0.71, 4.18, 3.05, 0.71, "Open the Poll Result", url=results, fill="E8E5DE", color=INK, size=20)
    text(s, 0.69, 5.04, 6.7, 0.45, f"If prompted, enter {code}.", 17, "C9C4B9", autofit=False)
    text(s, 8.16, 1.15, 4.4, 0.4, "SCAN TO VOTE", 16, WHITE, bold=True, align="c", autofit=False)
    card(s, 8.16, 1.84, 4.4, 3.2, fill="0E0E0C", shadow=False)
    text(s, 8.16, 1.95, 4.4, 1.05, code, 58, "C8F06A", bold=True, font=SERIF, align="c", anchor="m", autofit=False)
    card(s, 9.4, 3.08, 1.92, 1.82, fill=WHITE, shadow=False)
    img = qrcode.make(join, border=1); bio = io.BytesIO(); img.save(bio, format="PNG"); bio.seek(0)
    pic = s.shapes.add_picture(bio, Inches(9.55), Inches(3.15), Inches(1.68), Inches(1.68))
    pic.click_action.hyperlink.address = join
    footer(D, s)
    s.notes_slide.notes_text_frame.text = (
        f"Live poll room {code} (always active, one question). Learners scan the QR or open {join}. Show the tally: {results}. "
        "Before each new class clear the old votes: python3 courseware/.claude/scripts/livepoll_rooms.py --reset. " + (notes or ""))
    return s

def quiz(D, topic, qs):
    """Clickable knowledge check: a question slide whose four answers each jump to a reveal slide (answer + why)."""
    first = None
    for n, (q, opts, ok, why) in enumerate(qs, 1):
        kq, kr = f"q{topic}-{n}", f"q{topic}-{n}r"
        s = anchor(kq, D.new()); first = first or s
        header(D, s, f"Topic {topic} · Knowledge check · Question {n} of {len(qs)}", q, "Click your answer. Discuss with your neighbour first.")
        map_button(D, s)
        for i, o in enumerate(opts):
            r, c = divmod(i, 2)
            sh = button(s, 0.6 + c * 6.1, 2.5 + r * 1.85, 5.95, 1.6, f"{'ABCD'[i]}   {o}", kr, fill=WHITE, color=INK, size=18,
                        bold=False, line_=K.RULE)
            sh.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT; sh.text_frame.margin_left = Inches(0.3)
        text(s, 0.6, 6.35, 12.1, 0.4, "Clicking any answer opens the explanation.", 12, MUTED, autofit=False)
        s.notes_slide.notes_text_frame.text = f"Knowledge check. Give pairs 30 seconds, then click the answer the room chose. Correct: {'ABCD'[ok]}. {why}"
        s = anchor(kr, D.new()); header(D, s, f"Topic {topic} · Knowledge check · Answer {n} of {len(qs)}", q)
        map_button(D, s)
        for i, o in enumerate(opts):
            r, c = divmod(i, 2); x = 0.6 + c * 6.1; y = 2.05 + r * 1.2; right = i == ok
            card(s, x, y, 5.95, 1.05, fill=GOOD if right else WHITE, shadow=right, line=None if right else K.RULE)
            text(s, x + 0.3, y + 0.05, 5.4, 0.95, f"{'ABCD'[i]}   {o}", 15, WHITE if right else DIM, bold=right, anchor="m", minpt=10.5)
        card(s, 0.6, 4.6, 12.1, 1.55, fill=CHAR)
        rich(s, 0.9, 4.72, 11.5, 1.35, [[("WHY  ", dict(color=ACC, bold=True, size=15)), (why, dict(color=WHITE, size=16, font=SERIF))]], anchor="m")
        nxt = f"q{topic}-{n + 1}" if n < len(qs) else None
        if nxt: button(s, 10.35, 6.35, 2.35, 0.45, "Next question  ▶", nxt, size=12)
        else: text(s, 6.6, 6.4, 6.1, 0.4, "Knowledge check complete · continue", 12.5, ACC, bold=True, align="r", autofit=False)
        s.notes_slide.notes_text_frame.text = "Reveal and explain: " + why
    return first

# ------------------------------------------------------------------ media
def video(D, kicker, title, url, points, sub=None, src=None, name=None, dark=False):
    """A YouTube video that plays inside PowerPoint (click it in Slide Show; Enable Content first), with what to watch for."""
    from pptx_online_video import add_online_video
    s = D.new(dark=dark); header(D, s, kicker, title, sub)
    top = 2.4 if sub else 2.0
    w = 7.3; h = w * 9 / 16
    add_online_video(s, url, 0.6, top, w, h, poster=None, name=name or title)
    text(s, 8.25, top - 0.02, 4.45, 0.4, "WATCH FOR", 12, ACC, bold=True, autofit=False)
    n = len(points); rh = (h + 0.2) / n
    for i, (t_, d) in enumerate(points):
        y = top + 0.42 + i * rh
        circle(s, 8.25, y + 0.03, 0.44, ACC)
        text(s, 8.25, y + 0.03, 0.44, 0.44, str(i + 1), 14, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, 8.85, y, 3.85, 0.42, t_, 15, WHITE if dark else INK, bold=True, font=SERIF, minpt=11)
        text(s, 8.85, y + 0.4, 3.85, rh - 0.45, d, 12, SOFT if dark else MUTED, minpt=9)
    if src: K.source(D, s, src)
    return s

def shot(D, kicker, title, path, steps, sub=None, label=None, tipt=None, src=None):
    """Screenshot of a tool on the left, numbered steps on the right."""
    s = D.new(); header(D, s, kicker, title, sub)
    top = 2.4 if sub else 2.0; bot = 6.2 if tipt else 6.7
    picture(s, path, 0.6, top, maxw=7.4, maxh=bot - top - (0.42 if label else 0))
    if label: text(s, 0.6, bot - 0.28, 7.4, 0.28, label, 10.5, TEAL, bold=True, align="c", autofit=False)
    for i, (t_, d) in enumerate(steps):
        y = top + i * (bot - top) / len(steps)
        circle(s, 8.35, y + 0.04, 0.5, ACC)
        text(s, 8.35, y + 0.04, 0.5, 0.5, str(i + 1), 16, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, 9.0, y, 3.7, 0.45, t_, 16, INK, bold=True, font=SERIF, minpt=11)
        text(s, 9.0, y + 0.45, 3.7, (bot - top) / len(steps) - 0.5, d, 12.5, MUTED, minpt=9)
    if tipt: tip(D, s, tipt, y=6.4)
    if src: K.source(D, s, src)
    return s

# ------------------------------------------------------------------ drawn figures
def _shape(s, kind, x, y, w, h, fill, line_=None):
    sh = s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
    if line_: sh.line.color.rgb = RGBColor.from_string(line_); sh.line.width = Pt(1.25)
    else: sh.line.fill.background()
    sh.shadow.inherit = False
    return sh

def person(s, cx, top, h, view="front", head=True, shirt=SHIRT, legs=True):
    """A simple standing figure, height h from the top of the head to the shoes. view: front or back."""
    hd = h * 0.135; tw = h * 0.25; th = h * 0.33; ty = top + hd * 1.02
    if head:
        _shape(s, MSO_SHAPE.OVAL, cx - hd * 0.42, top, hd * 0.84, hd, SKIN if view == "front" else HAIR)
        if view == "front": _shape(s, MSO_SHAPE.OVAL, cx - hd * 0.46, top - hd * 0.04, hd * 0.92, hd * 0.42, HAIR)
        else: _shape(s, MSO_SHAPE.OVAL, cx - hd * 0.12, top + hd * 0.62, hd * 0.24, hd * 0.55, HAIR)   # low ponytail
    else:
        sh = _shape(s, MSO_SHAPE.OVAL, cx - hd * 0.42, top, hd * 0.84, hd, GREYBG, line_=WHITE)
        sh.line.dash_style = 4
    _shape(s, MSO_SHAPE.RECTANGLE, cx - hd * 0.13, ty - hd * 0.06, hd * 0.26, hd * 0.12, SKIN)
    _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, cx - tw / 2, ty, tw, th, shirt)
    aw = tw * 0.22
    for sx in (-1, 1):
        ax = cx + sx * (tw / 2 + aw * 0.45) - aw / 2
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, ax, ty + 0.02, aw, th * 0.62, shirt)
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, ax + aw * 0.08, ty + th * 0.6, aw * 0.84, th * 0.42, SKIN)
    wx = cx + (tw / 2 + aw * 0.45) - aw / 2 if view == "front" else cx - (tw / 2 + aw * 0.45) - aw / 2
    _shape(s, MSO_SHAPE.RECTANGLE, wx + aw * 0.05, ty + th * 0.76, aw * 0.9, th * 0.07, SILVER)      # silver watch, left wrist
    if not legs: return
    ly = ty + th * 0.94; lh = h - (ly - top) - h * 0.06; lw = tw * 0.42
    for sx in (-1, 1):
        _shape(s, MSO_SHAPE.RECTANGLE, cx + (sx * 0.27 * tw) - lw / 2, ly, lw, lh, TROUSER)
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, cx + (sx * 0.27 * tw) - lw * 0.6, ly + lh - 0.02, lw * 1.2, h * 0.05, SHOE)

def face(s, cx, cy, d, collar=True):
    """A face close-up: hair, face, eyes, brows, mouth, collar."""
    if collar: _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, cx - d * 0.62, cy + d * 0.42, d * 1.24, d * 0.5, SHIRT)
    _shape(s, MSO_SHAPE.RECTANGLE, cx - d * 0.13, cy + d * 0.3, d * 0.26, d * 0.2, SKIN)
    _shape(s, MSO_SHAPE.OVAL, cx - d * 0.52, cy - d * 0.58, d * 1.04, d * 1.0, HAIR)
    _shape(s, MSO_SHAPE.OVAL, cx - d * 0.4, cy - d * 0.42, d * 0.8, d * 0.92, SKIN)
    _shape(s, MSO_SHAPE.OVAL, cx - d * 0.44, cy - d * 0.5, d * 0.88, d * 0.3, HAIR)
    for sx in (-1, 1):
        _shape(s, MSO_SHAPE.OVAL, cx + sx * d * 0.16 - d * 0.06, cy - d * 0.05, d * 0.12, d * 0.08, HAIR)
        _shape(s, MSO_SHAPE.RECTANGLE, cx + sx * d * 0.16 - d * 0.08, cy - d * 0.14, d * 0.16, d * 0.025, HAIR)
    _shape(s, MSO_SHAPE.RECTANGLE, cx - d * 0.09, cy + d * 0.25, d * 0.18, d * 0.025, "A0524A")

def charsheet(D, kicker, title, path, notes_, sub=None, label=None, tipt=None, src=None):
    """The three-panel character sheet as LahLah Drama shows it (two real cards), the panels of the first one numbered to match notes_ (3 title, desc)."""
    s = D.new(); header(D, s, kicker, title, sub)
    top = 2.4 if sub else 2.0; bot = 6.7
    x, y, w, h = picture(s, path, 0.6, top, maxw=5.6, maxh=bot - top - 0.38)
    if label: text(s, 0.6, bot - 0.28, 5.6, 0.28, label, 10.5, TEAL, bold=True, align="c", autofit=False)
    for i in range(3):   # panel positions measured on the capture: image left 2.6%, top 3.8%, width 53.1%, height 42.6%
        cx = x + w * (0.0263 + 0.5309 * i / 3) + 0.06; cy = y + h * (0.0376 + 0.4264) - 0.35
        circle(s, cx, cy, 0.29, ACC)
        text(s, cx, cy, 0.29, 0.29, str(i + 1), 11, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
    rx = 6.75; rh = 1.03
    for i, (t_, d) in enumerate(notes_):
        yy = top + i * rh
        circle(s, rx, yy + 0.04, 0.5, ACC)
        text(s, rx, yy + 0.04, 0.5, 0.5, str(i + 1), 16, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, rx + 0.65, yy, 5.3, 0.4, t_, 17, INK, bold=True, font=SERIF, minpt=12)
        text(s, rx + 0.65, yy + 0.4, 5.3, rh - 0.46, d, 13.5, MUTED, minpt=11)
    if tipt:
        ty = top + 3 * rh + 0.08
        box(s, rx, ty, 5.95, bot - ty - 0.02, fill="EFEBE2")
        text(s, rx + 0.2, ty + 0.08, 5.55, bot - ty - 0.18, tipt, 13, CHAR, anchor="m", minpt=11)
    if src: K.source(D, s, src)
    return s

def _frame(s, x, y, w, h, kind):
    """One 9:16 mini frame drawn for a camera angle or shot size."""
    box(s, x - 0.04, y - 0.04, w + 0.08, h + 0.08, fill=CHAR, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    box(s, x, y, w, h, fill="EFEBE2")
    cx = x + w / 2
    if kind == "ECU":
        face(s, cx, y + h * 0.48, w * 0.92, collar=False)
    elif kind == "CU": face(s, cx, y + h * 0.36, w * 0.75)
    elif kind == "MS": person(s, cx, y + h * 0.1, h * 1.85, legs=False)
    elif kind == "WS":
        box(s, x, y + h * 0.78, w, 0.01, fill=SOFT); person(s, cx, y + h * 0.42, h * 0.38)
    elif kind == "OTS":
        face(s, cx + w * 0.14, y + h * 0.3, w * 0.5)
        _shape(s, MSO_SHAPE.OVAL, x + w * 0.02, y + h * 0.5, w * 0.5, w * 0.58, HAIR)
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + w * 0.0, y + h * 0.72, w * 0.62, h * 0.27, "6E6A63")
    elif kind == "LOW":
        box(s, x, y + h * 0.93, w, 0.01, fill=SOFT); person(s, cx + w * 0.08, y + h * 0.06, h * 0.86)
        _shape(s, MSO_SHAPE.UP_ARROW, x + w * 0.04, y + h * 0.72, w * 0.18, h * 0.18, ACC)
    elif kind == "HIGH":
        box(s, x, y + h * 0.25, w, 0.01, fill=SOFT); person(s, cx, y + h * 0.5, h * 0.3)
        _shape(s, MSO_SHAPE.DOWN_ARROW, x + w * 0.04, y + h * 0.05, w * 0.18, h * 0.18, ACC)
    elif kind == "TOP":
        _shape(s, MSO_SHAPE.RECTANGLE, x + w * 0.1, y + h * 0.42, w * 0.8, h * 0.3, "8A6E52")
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + w * 0.33, y + h * 0.5, w * 0.34, h * 0.12, SILVER)
        _shape(s, MSO_SHAPE.OVAL, cx - w * 0.16, y + h * 0.2, w * 0.32, w * 0.32, HAIR)
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, cx - w * 0.3, y + h * 0.28, w * 0.6, h * 0.1, SHIRT)
    elif kind == "INSERT":
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + w * 0.12, y + h * 0.4, w * 0.76, h * 0.22, SILVER)
        for k in range(4):
            if k != 2: _shape(s, MSO_SHAPE.RECTANGLE, x + w * (0.2 + k * 0.16), y + h * 0.36, w * 0.1, h * 0.12, "F3E6C8")
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + w * 0.66, y + h * 0.58, w * 0.3, h * 0.08, SKIN)
    elif kind == "POV":
        _shape(s, MSO_SHAPE.RECTANGLE, x, y + h * 0.55, w, h * 0.45, "8A6E52")
        _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + w * 0.25, y + h * 0.62, w * 0.5, h * 0.16, SILVER)
        for sx in (0.05, 0.62): _shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + w * sx, y + h * 0.78, w * 0.33, h * 0.24, SKIN)
        person(s, cx, y + h * 0.1, h * 0.45, shirt="7E5A8C")

def angles(D, kicker, title, items, sub=None, tipt=None, cols=4):
    """A grid of mini 9:16 frames. items: (kind, label, what it makes the viewer feel)."""
    s = D.new(); header(D, s, kicker, title, sub)
    top = 2.4 if sub else 2.0; bot = 6.2 if tipt else 6.75
    rows_ = (len(items) + cols - 1) // cols; cw = 12.1 / cols; rh = (bot - top) / rows_
    fh = rh - 0.25; fw = fh * 9 / 16
    for i, (kind, lab, d) in enumerate(items):
        r, c = divmod(i, cols); x = 0.6 + c * cw; y = top + r * rh
        _frame(s, x + 0.05, y + 0.05, fw, fh, kind)
        tx = x + fw + 0.22; tw = cw - fw - 0.32
        text(s, tx, y + 0.05, tw, 0.4, lab, 14, INK, bold=True, font=SERIF, minpt=10)
        text(s, tx, y + 0.5, tw, fh - 0.5, d, 11, MUTED, minpt=8.5, lh=1.08)
    if tipt: tip(D, s, tipt, y=6.4)
    return s

COVERS = [("THE KUEH\nHEIRESS", ACC, True), ("THE NIGHT\nFLORIST", PLUM, False), ("MY LANDLORD'S\nSON", TEAL, False),
          ("BILLION\nDOLLAR HAWKER", OLIVE, False), ("THIRTY DAYS\nTO SELL", CHAR, False), ("THE SECOND\nRECIPE", ACC_D, False)]
def covers(D, kicker, title, points, sub=None, tipt=None):
    """A drama-app home screen: a grid of 3:4 covers in a phone, with what makes one cover win the tap."""
    s = D.new(); header(D, s, kicker, title, sub)
    top = 2.35 if sub else 1.95; h = (6.2 if tipt else 6.65) - top; w = h * 9 / 16; x0 = 0.9
    box(s, x0 - 0.08, top - 0.08, w + 0.16, h + 0.16, fill=CHAR, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    box(s, x0, top, w, h, fill="141311")
    text(s, x0 + 0.1, top + 0.06, w - 0.2, 0.25, "For you  ·  Trending  ·  New", 8.5, SOFT, bold=True, autofit=False)
    gw = (w - 0.3) / 2; gh = gw * 4 / 3
    for i, (t_, fill, hero) in enumerate(COVERS):
        r, c = divmod(i, 2); cx = x0 + 0.1 + c * (gw + 0.1); cy = top + 0.38 + r * (gh + 0.1)
        if cy + gh > top + h: break
        box(s, cx, cy, gw, gh, fill=CHAR if hero else fill, line=ACC if hero else None, lw=2.5 if hero else 1)
        if hero: face(s, cx + gw * 0.5, cy + gh * 0.3, gw * 0.46, collar=False)
        text(s, cx + 0.03, cy + gh * 0.56 if hero else cy + gh * 0.3, gw - 0.06, gh * 0.3, t_, 8.5 if hero else 7.5, "F2C14E" if hero else WHITE,
             bold=True, font=SERIF, align="c", anchor="m", minpt=6, lh=1.0)
        text(s, cx + 0.03, cy + gh - 0.2, gw - 0.06, 0.18, "EP 1 FREE", 6.5, WHITE, bold=True, autofit=False)
    px = x0 + w + 0.7; pw = 12.7 - px; n = len(points); rh = (h + 0.1) / n
    for i, (ic, t_, d) in enumerate(points):
        y = top + i * rh
        icon(s, ic, px, y + 0.04, 0.5)
        text(s, px + 0.65, y - 0.02, pw - 0.65, 0.4, t_, 15, INK, bold=True, font=SERIF, minpt=11)
        text(s, px + 0.65, y + 0.38, pw - 0.65, rh - 0.44, d, 12, MUTED, minpt=9)
    if tipt: tip(D, s, tipt, y=6.4)
    return s

SPINE = [("HOOK", ACC), ("CONTEXT", TEAL), ("ESCALATION", PLUM), ("CLIFF", CHAR)]
def chain(D, kicker, title, eps, sub=None, tipt=None):
    """Episodes as four-part bars; each cliffhanger arrow lands on the next episode's hook. eps: (label, hook, cliff)."""
    s = D.new(); header(D, s, kicker, title, sub)
    top = 2.45 if sub else 2.05; n = len(eps); gap = 0.55; ew = (12.1 - gap * (n - 1)) / n
    for i, (lab, hk, cl) in enumerate(eps):
        x = 0.6 + i * (ew + gap)
        text(s, x, top, ew, 0.35, lab, 15, INK, bold=True, font=SERIF, align="c", autofit=False)
        widths = [0.16, 0.34, 0.3, 0.2]; xx = x
        for (seg, fill), wf in zip(SPINE, widths):
            box(s, xx, top + 0.45, ew * wf - 0.02, 0.6, fill=fill)
            text(s, xx, top + 0.45, ew * wf - 0.02, 0.6, seg, 9 if seg != "ESCALATION" else 8, WHITE, bold=True, align="c", anchor="m", minpt=6, autofit=False)
            xx += ew * wf
        card(s, x, top + 1.25, ew, 1.15); text(s, x + 0.15, top + 1.31, ew - 0.3, 0.3, "OPENS ON", 9.5, ACC, bold=True, autofit=False)
        text(s, x + 0.15, top + 1.59, ew - 0.3, 0.76, hk, 12, INK, minpt=9)
        card(s, x, top + 2.55, ew, 1.25, fill=CHAR); text(s, x + 0.15, top + 2.61, ew - 0.3, 0.3, "STOPS ONE MOMENT TOO EARLY", 9.5, ACC, bold=True, autofit=False)
        text(s, x + 0.15, top + 2.89, ew - 0.3, 0.86, cl, 12, WHITE, minpt=9)
        if i < n - 1:
            _shape(s, MSO_SHAPE.RIGHT_ARROW, x + ew + 0.06, top + 3.0, gap - 0.12, 0.35, ACC)
            _shape(s, MSO_SHAPE.UP_ARROW, x + ew + gap * 0.5 - 0.1, top + 1.65, 0.2, 1.3, SOFT)
    if tipt: tip(D, s, tipt, y=6.4)
    return s

def ladder(D, kicker, title, steps, sub=None, tipt=None, src=None):
    """Rising steps, left to right: where the money comes from as the audience grows. steps: (icon, title, desc)."""
    s = D.new(); header(D, s, kicker, title, sub)
    top = 2.4 if sub else 2.0; bot = 6.2 if tipt else 6.7; n = len(steps); gap = 0.12; w = (12.1 - gap * (n - 1)) / n
    for i, (ic, t_, d) in enumerate(steps):
        x = 0.6 + i * (w + gap); lift = (n - 1 - i) * 0.32; y = top + lift; hh = bot - y
        card(s, x, y, w, hh, fill=CHAR if i == n - 1 else WHITE)
        box(s, x, y, w, 0.09, fill=[TEAL, TEAL, ACC, ACC, PLUM][min(i, 4)])
        icon(s, ic, x + 0.2, y + 0.28, 0.5, fill=ACC if i >= 2 else TEAL)
        text(s, x + 0.8, y + 0.25, w - 0.9, 0.56, t_, 14, WHITE if i == n - 1 else INK, bold=True, font=SERIF, minpt=10, anchor="m")
        text(s, x + 0.2, y + 0.95, w - 0.38, hh - 1.05, d, 11.5, SOFT if i == n - 1 else MUTED, minpt=8.5)
    if tipt: tip(D, s, tipt, y=6.4)
    if src: K.source(D, s, src)
    return s

# ------------------------------------------------------------------ v3.0 components (24 Dec 2026): real frames and the learner's own-prompt challenge
def frames(D, kicker, title, items, sub=None, tipt=None, src=None):
    """A row of real vertical pictures with a caption under each. items: (absolute path, label, description)."""
    s = D.new(); header(D, s, kicker, title, sub)
    top = 2.35 if sub else 1.95; bot = 6.2 if tipt else 6.65; n = len(items); cw = 12.1 / n
    ch = 0.95; ph = bot - top - ch; pw = min(ph * 9 / 16, cw - 0.25); ph = pw * 16 / 9
    for i, (path, lab, d) in enumerate(items):
        x = 0.6 + i * cw; px = x + (cw - pw) / 2
        picture(s, path, px, top, w=pw, h=ph)
        circle(s, px - 0.12, top - 0.12, 0.42, ACC)
        text(s, px - 0.12, top - 0.12, 0.42, 0.42, str(i + 1), 13, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, x + 0.05, top + ph + 0.1, cw - 0.1, 0.32, lab, 13, INK, bold=True, font=SERIF, align="c", minpt=9.5)
        text(s, x + 0.05, top + ph + 0.42, cw - 0.1, ch - 0.44, d, 11, MUTED, align="c", minpt=8.5, lh=1.05)
    if tipt: tip(D, s, tipt, y=6.4)
    if src: K.source(D, s, src)
    return s

def challenge(D, kicker, lab):
    """The lab's challenge: the learner writes their own prompt, captures the result and uploads it."""
    c = lab["own_prompt"]
    s = D.new(dark=True); header(D, s, kicker + " · Your challenge", f"Challenge: {c['title']}", c["task"])
    top = 2.55
    card(s, 0.6, top, 6.5, 4.1, fill="141311", shadow=False)
    text(s, 0.85, top + 0.12, 6.0, 0.3, "START FROM THIS FRAME. THE WORDS ARE YOURS.", 10.5, ACC, bold=True, autofit=False)
    text(s, 0.85, top + 0.45, 6.0, 3.55, c["frame"], 12.5, LIGHT, font=MONO, minpt=8.5, lh=1.12)
    card(s, 7.3, top, 5.4, 1.95, fill=PANEL, shadow=False)
    text(s, 7.55, top + 0.1, 4.9, 0.3, "YOUR PROMPT MUST HAVE", 10.5, ACC, bold=True, autofit=False)
    text(s, 7.55, top + 0.42, 4.95, 1.48, "\n".join("✓  " + m for m in c["must"]), 12.5, WHITE, minpt=9, lh=1.1)
    for i, (ic, hd, tx) in enumerate([("camera", "Capture", c["capture"]), ("send", "Upload", c["upload"])]):
        y = top + 2.1 + i * 1.04
        card(s, 7.3, y, 5.4, 0.96, fill=ACC_D if i else PANEL, shadow=False)
        icon(s, ic, 7.48, y + 0.23, 0.5, fill=ACC if not i else TEAL)
        text(s, 8.15, y + 0.06, 4.4, 0.3, hd, 13.5, WHITE, bold=True, font=SERIF, autofit=False)
        text(s, 8.15, y + 0.36, 4.45, 0.58, tx, 11.5, LIGHT, minpt=8.5, lh=1.04)
    return s
