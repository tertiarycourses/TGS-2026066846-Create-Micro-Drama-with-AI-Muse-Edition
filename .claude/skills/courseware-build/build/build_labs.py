#!/usr/bin/env python3
"""Builds labs/lab-NN-*/ (LAB-NN-Instructions.pdf + data/ + scripts/ + outputs/), labs/trainer-reference/ and
prompts/index.html from data_labs.py and mock_data.py.
House rule: each lab is one folder holding mock data, scripts and the instructions as a PDF; no Markdown in lab
folders; prompts are copied from the one-click page. Never deletes: it overwrites.
Every reference answer is run through its lab's checker; the build stops if one fails."""
import html, json, os, stat, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import course_data as C
from data_labs import LABS
import mock_data as M

def _find_repo(start):
    env = os.environ.get("COURSE_REPO")
    if env and os.path.isdir(env): return env
    d = start
    for _ in range(8):
        d = os.path.dirname(d)
        if os.path.isdir(os.path.join(d, "courseware")) and os.path.isdir(os.path.join(d, "labs")): return d
    raise SystemExit("repo not found")
REPO = _find_repo(HERE)
MAPF = os.path.join(HERE, "slide_map.json"); MAP = json.load(open(MAPF)) if os.path.exists(MAPF) else {}
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SYNTH = M.NOTE
FOOT = f"Part of the course {C.TITLE} ({C.COURSE_CODE}) · © 2026 {C.ORG} · {C.UEN} · www.tertiarycourses.com.sg"

CSS = """:root{--ink:#21201C;--muted:#6B6862;--acc:#C2603F;--teal:#3A7D7B;--rule:#E3DFD6;--bg:#FAF9F5;--panel:#FFFFFF;--code:#2B2924}
*{box-sizing:border-box}body{font-family:Calibri,'Segoe UI',Arial,sans-serif;color:var(--ink);background:var(--bg);line-height:1.5;font-size:16px;margin:0}
h1,h2,h3{font-family:Cambria,Georgia,serif;line-height:1.2}h1{font-size:30px;margin:6px 0}h2{font-size:21px;margin:22px 0 8px;border-bottom:1px solid var(--rule);padding-bottom:4px}h3{font-size:16.5px;margin:0 0 6px}
.wrap{max-width:860px;margin:auto;padding:22px}.k{color:var(--acc);font-weight:700;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;margin:0}.meta{color:var(--muted);font-size:14px}
.hook{font-family:Cambria,Georgia,serif;font-size:18px;font-style:italic}.step{background:var(--panel);border:1px solid var(--rule);border-radius:9px;padding:12px 14px;margin:10px 0;break-inside:avoid}
pre{background:var(--code);color:#F1EDE4;padding:11px 13px;border-radius:7px;white-space:pre-wrap;word-wrap:break-word;overflow-wrap:anywhere;font:12.5px/1.45 Menlo,Consolas,monospace;margin:7px 0}
pre.cmd{background:#16302F}.exp{color:#2D6664;font-size:14.5px;margin:6px 0 0}.shot{background:#F6E7DF;border-left:4px solid var(--acc);padding:7px 11px;border-radius:5px;font-weight:700;font-size:14px;margin:7px 0 0}
table{border-collapse:collapse;width:100%;font-size:14px;margin:6px 0}th,td{border:1px solid var(--rule);padding:6px 8px;vertical-align:top;background:#fff;text-align:left}th{background:#21201C;color:#fff}
.card{background:#21201C;color:#E8E5DE;padding:10px 13px;border-radius:8px;margin:10px 0}.note{background:#fff;border:1px dashed var(--acc);padding:9px 12px;border-radius:8px;font-size:14px}.foot{color:var(--muted);font-size:12px;margin-top:20px;border-top:1px solid var(--rule);padding-top:8px}
code{font:13px Menlo,Consolas,monospace}a{color:var(--acc)}"""
PRINT = "@page{size:A4;margin:14mm}body{background:#fff;font-size:13.5px}.wrap{max-width:none;padding:0}.step{border-color:#ddd}h2,h3,.k{break-after:avoid}tr{break-inside:avoid}table tr:first-child,h2+p{break-after:avoid}"
def e(t): return html.escape(str(t))

import re, shutil
def skill_desc(name):
    """The one-sentence description in a Muse skill's skill.yaml (labs/skills/<name>/skill.yaml)."""
    t = open(os.path.join(REPO, "labs", "skills", name, "skill.yaml"), encoding="utf-8").read()
    m = re.search(r'^description:\s*"(.+?)"\s*$', t, re.M)
    return (m.group(1) if m else "").strip()

def slides_of(L):
    a, b = MAP.get(f"lab{L['num']}"), MAP.get(f"lab{L['num']}end")
    return f"slides {a} to {b - 1}" if a and b else ""

def challenge_html(L):
    """The own-prompt challenge: frame to fill in, what it must have, what to capture and what to upload."""
    c = L["own_prompt"]
    return (f"<h2>Challenge: write your own prompt</h2><div class='step chal'><h3>{e(c['title'])}</h3><p>{e(c['task'])}</p><p class='k'>Fill in this frame. The words are yours.</p><pre class='frame'>{e(c['frame'])}</pre>"
            "<p><b>Your prompt must have:</b></p><ul>" + "".join(f"<li>☐ {e(m)}</li>" for m in c["must"]) + "</ul>"
            f"<p class='shot'>📸 Capture: {e(c['capture'])}</p><p class='shot'>⬆ Upload: {e(c['upload'])}</p></div>")

def lab_html(L):
    F = M.FILES[L["code"]]
    p = [f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{L['label']}: {e(L['title'])}</title><style>{CSS}{PRINT}</style></head><body><div class='wrap'>",
         f"<p class='k'>{C.COURSE_CODE} · Topic {C.UNIT_LABEL[L['topic']]}, {L['stage']} · {L['label']} · Day {L['day']} · {L['minutes']} min · {L['lo']}</p><h1>{e(L['title'])}</h1>"
         f"<p class='meta'>{e(C.TITLE)} · Version {C.VERSION} · {C.VERSION_DATE}" + (f" · Deck {slides_of(L)}" if slides_of(L) else "") + "</p>",
         f"<p class='hook'>{e(L['hook'])}</p><p><b>Goal:</b> {e(L['goal'])}</p><h2>Your mission</h2><p>{e(L['scenario'])}</p>",
         "<h2>You will hand in</h2><ul>" + "".join(f"<li>{e(d)}</li>" for d in L["deliverables"]) + "</ul>",
         f"<p><b>Tools:</b> {e(L['tools'])}<br><b>Your call:</b> {e(L['human'])}</p>",
         f"<p class='note'><b>Copy prompts in one click:</b> open <code>prompts/index.html</code> in the course folder (it works offline), or <a href='{C.PROMPTS_URL}#lab-{L['code']}'>{C.PROMPTS_URL}#lab-{L['code']}</a>.</p>",
         "<h2>Before you start</h2><ul>" + "".join(f"<li>{e(x)}</li>" for x in L["prereq"]) + "</ul>",
         ("<h2>Muse skills for this lab</h2><p>Optional. The prompts below work when you paste them into Muse. Installed as custom skills, these do the same steps for you and stop before any video is made or anything is posted. "
          "They are in this folder's <code>skills/</code> subfolder; the zips are in <code>labs/skills/zips/</code>.</p><table><tr><th>Skill</th><th>What it does</th></tr>"
          + "".join(f"<tr><td><code>{e(k)}</code></td><td>{e(skill_desc(k))}</td></tr>" for k in L.get("skills", [])) + "</table>"
          "<p class='meta'>Install in Muse: attach the skill's zip in a Muse chat and type <i>Install this as a custom skill in ~/workspace/custom-skills/ and confirm it loads.</i> "
          "Muse unpacks it and finds it with its skill search. Do this once; the skill stays for later chats.</p>") if L.get("skills") else "",
         "<h2>What is in this folder</h2><table><tr><th>File</th><th>What it is</th></tr>" +
         "".join(f"<tr><td><code>data/{e(f)}</code></td><td>{e(M.DESCR.get(f, ''))}</td></tr>" for f in sorted(F["data"])) +
         "".join(f"<tr><td><code>scripts/{e(f)}</code></td><td>{e(M.SDESCR.get(f, ''))}</td></tr>" for f in sorted(F["scripts"])) +
         "<tr><td><code>outputs/</code></td><td>Empty. Save your work here.</td></tr></table>",
         "<p class='meta'>You do not write code. The scripts are optional checkers: run them if Python 3 is installed, or paste the check prompt into your AI assistant instead. "
         "Open the CSV templates in Excel, Numbers or Google Sheets and save them as CSV.</p><h2>Steps</h2>"]
    for i, st in enumerate(L["steps"], 1):
        p.append(f"<div class='step'><h3>{i}. {e(st['title'])}</h3>")
        if st.get("body"): p.append(f"<p>{e(st['body'])}</p>")
        if st.get("prompt"): p.append(f"<p class='k'>Prompt · paste into {e(st.get('where', 'your AI assistant'))}</p><pre>{e(st['prompt'])}</pre>")
        if st.get("cmd"): p.append(f"<p class='k'>Optional check · run in a terminal, from this lab folder</p><pre class='cmd'>{e(st['cmd'])}</pre>")
        if st.get("expect"): p.append(f"<p class='exp'>✓ You should see: {e(st['expect'])}</p>")
        if st.get("shot"): p.append(f"<p class='shot'>📸 Take the screenshot for {e(L['shot'])} when this step is done. You will paste it into your Practical Exam paper.</p>")
        p.append("</div>")
    p.append(challenge_html(L))
    p += ["<h2>Test it</h2><ul>" + "".join(f"<li>☐ {e(v)}</li>" for v in L["verify"]) + "</ul>"]
    if L.get("check_cmd"): p.append(f"<p class='k'>Optional check</p><pre class='cmd'>{e(L['check_cmd'])}</pre>")
    p += [f"<div class='card'><b>Checkpoint:</b> {e(L['check'])}</div>",
          "<h2>If something goes wrong</h2><table><tr><th>What you see</th><th>What to do</th></tr>" + "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a, b in L["trouble"]) + "</table>",
          f"<h2>Finished early?</h2><p>{e(L['challenge'])}</p><p class='foot'>{e(SYNTH)}<br>{e(FOOT)}</p></div></body></html>"]
    return "".join(p)

def to_pdf(txt, out):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "page.html"); open(src, "w", encoding="utf-8").write(txt)
        for t_ in range(4):
            r_ = subprocess.run([CHROME, "--headless=new", f"--user-data-dir={td}/chrome{t_}", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={out}", "file://" + src], capture_output=True)
            if r_.returncode == 0: break
            __import__("time").sleep(5)
        else: raise RuntimeError(r_.stderr.decode()[-400:])
        subprocess.run(["python3", str(__import__("pathlib").Path.home() / ".claude/skills/wsq-courseware/scripts/pdf_compat.py"), "--fix", str(out)], check=True, capture_output=True)   # Chrome prints PDF 1.4, unlinearised; learners get linearised 1.5 (TGS-2024042309 QA, 1 Dec 2026)

def prompts_page():
    nav = "<a href='#skills'>Skills</a>" + "".join(f"<span class='tn'>{s['num']} {s['title']}</span>" + "".join(f"<a href='#lab-{LABS[u - 1]['code']}'>{LABS[u - 1]['label']}</a>" for u in s["units"]) for s in C.STAGES)
    sk = sorted({k for L in LABS for k in L.get("skills", [])} | {"micro_drama_showrunner"})
    skills_html = ("<section class='lab' id='skills'><p class='k'>Muse skills · optional · free</p><h2>Nine skills that run the labs in Muse</h2>"
                   "<p class='hook'>Copy a prompt below into Muse, or install a skill and let Muse do the step, with a stop before any video is made or anything is posted.</p>"
                   + "".join(f"<div class='plain'><b>{e(k)}</b> · <a href='../labs/skills/zips/{e(k)}.zip'>download zip</a> · <a href='../labs/skills/{e(k)}/SKILL.md'>read it</a>"
                             f"<p>{e(skill_desc(k))} Used in: {e(', '.join(L['label'] for L in LABS if k in L.get('skills', [])) or 'every lab')}.</p></div>" for k in sk)
                   + "<div class='plain'><b>Install</b><p>In Muse (muse.ai, the Muse app or WhatsApp), attach the zip and type: Install this as a custom skill in ~/workspace/custom-skills/ and confirm it loads. "
                     "Each skill is a folder with skill.yaml and SKILL.md, the format Muse uses for its own custom skills.</p></div></section>")
    secs = []; n = 0
    for L in LABS:
        rel = f"../labs/{L['slug']}"; blocks = []; s_ = C.stage_of(L['num'])
        if L['num'] == s_['units'][0]: secs.append(f"<div class='topic' id='topic-{s_['num']}'><p class='k'>Topic {s_['num']} of 3 · Day {s_['day']}</p><h2>{e(s_['title'])}</h2><p>{e(s_['pitch'])}</p><p><b>Software:</b> {e(s_['software'])}. <b>You leave with:</b> {e(s_['outcome'])}.</p></div>")
        for i, st in enumerate(L["steps"], 1):
            if st.get("prompt"):
                n += 1
                blocks.append(f"<div class='prompt'><header><div><b>Step {i}. {e(st['title'])}</b><span class='ptool'>Paste into {e(st.get('where', 'your AI assistant'))}</span></div>"
                              f"<button class='copy' type='button' aria-label='Copy prompt for {L['label']} step {i}'>Copy</button></header>"
                              + (f"<p class='sb'>{e(st['body'])}</p>" if st.get("body") else "") + f"<pre>{e(st['prompt'])}</pre>"
                              + (f"<p class='sb'>Optional check, in a terminal from the lab folder: <code>{e(st['cmd'])}</code></p>" if st.get("cmd") else "")
                              + (f"<p class='exp'>✓ {e(st['expect'])}</p>" if st.get("expect") else "") + "</div>")
            else:
                blocks.append(f"<div class='plain'><b>Step {i}. {e(st['title'])}</b><p>{e(st.get('body', ''))}</p>"
                              + (f"<p>Optional check, in a terminal from the lab folder: <code>{e(st['cmd'])}</code></p>" if st.get("cmd") else "")
                              + (f"<p class='exp'>✓ {e(st['expect'])}</p>" if st.get("expect") else "") + "</div>")
            if st.get("shot"): blocks.append(f"<p class='shot'>📸 Screenshot for {e(L['shot'])}: you will paste it into your Practical Exam paper.</p>")
        secs.append(f"<section class='lab' id='lab-{L['code']}'><p class='k'>{L['label']} · Topic {C.UNIT_LABEL[L['topic']]} · Day {L['day']} · {L['minutes']} min · {L['lo']}"
                    + (f" · {e(L['shot'])}" if L.get("shot") else "") + f"</p><h2>{e(L['title'])}</h2><p class='hook'>{e(L['hook'])}</p>"
                    f"<p class='files'><a href='{rel}/LAB-{L['code']}-Instructions.pdf'>Instructions PDF</a> · <a href='{rel}/data/'>Data</a> · <a href='{rel}/scripts/'>Checkers</a></p>" + "".join(blocks) +
                    challenge_html(L) + f"<p class='check'><b>Checkpoint:</b> {e(L['check'])}</p><p><a href='#top'>Back to the top</a></p></section>")
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lab Prompts | {e(C.TITLE)}</title><style>{CSS}
.wrap{{max-width:900px;padding:24px 16px 70px}}nav{{position:sticky;top:0;z-index:2;background:var(--bg);padding:10px 0;border-bottom:1px solid var(--rule);display:flex;gap:6px;flex-wrap:wrap}}
nav a{{padding:7px 14px;border:1.5px solid var(--rule);border-radius:22px;text-decoration:none;font-weight:600;color:var(--ink);background:#fff}}nav a:hover{{border-color:var(--acc)}}
.tn{{align-self:center;font-size:13px;font-weight:700;color:var(--acc);margin-left:6px}}.topic{{background:#21201C;color:#E8E5DE;border-radius:14px;padding:16px 20px;margin:34px 0 0;scroll-margin-top:60px}}.topic h2{{color:#fff;margin:2px 0 6px;font-size:28px}}.topic p{{margin:5px 0}}
.lab{{padding-top:26px;scroll-margin-top:50px}}.prompt{{background:var(--panel);border:1px solid var(--rule);border-left:4px solid var(--acc);border-radius:10px;margin:0 0 14px;overflow:hidden}}
.prompt header{{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 14px}}.ptool{{display:block;font-size:13px;color:var(--muted)}}.prompt pre{{margin:0 14px 12px}}.prompt .exp,.sb{{margin:0 14px 12px;font-size:14.5px}}
.plain{{background:#fff;border:1px solid var(--rule);border-radius:10px;padding:10px 14px;margin:0 0 14px}}.plain p{{margin:5px 0;font-size:14.5px}}
.copy{{font:inherit;font-weight:700;padding:9px 20px;min-height:42px;border:0;border-radius:8px;background:var(--acc);color:#fff;cursor:pointer;flex:none}}.copy:hover{{background:#A94F31}}.copy:focus-visible{{outline:3px solid #21201C;outline-offset:2px}}.copy.done{{background:#3A7D7B}}
.shot{{margin:-6px 0 14px}}.check{{background:#21201C;color:#E8E5DE;padding:10px 14px;border-radius:10px}}.intro{{margin:18px 0;padding:14px 18px;border:2px dashed var(--acc);border-radius:12px;background:#fff}}
#status{{position:fixed;bottom:16px;right:16px;background:#21201C;color:#fff;padding:8px 14px;border-radius:8px;opacity:0;transition:opacity .2s}}#status.on{{opacity:1}}
@media(max-width:600px){{nav{{flex-wrap:nowrap;overflow:auto}}nav a{{flex:none}}h1{{font-size:26px}}pre{{font-size:12.5px}}.prompt header{{align-items:flex-start}}}}
</style></head><body><main class="wrap" id="top">
<p class="k">{C.COURSE_CODE} · Version {C.VERSION}</p><h1>Lab Prompts: Copy, Paste, Judge, Refine</h1>
<p class="meta">{e(C.TITLE)}. Six labs build one episode of {e(C.SERIES)} for {e(C.BRAND)}, a fictional kueh shop. Press <b>Copy</b>, paste into the tool named, then judge what comes back.
This page also works offline: open <code>prompts/index.html</code> from the downloaded course folder.</p>
<div class="intro"><b>Get the lab folders first.</b> Download the course folder from the LMS, or <a href="{C.REPO_URL}/archive/refs/heads/main.zip">download the course ZIP</a>, and unzip it.
Each folder under <code>labs/</code> holds the instructions as a PDF, the data, optional checkers and an empty <code>outputs/</code> folder for your work.<br>
<b>Three topics, three Practical Exam tasks.</b> Look for 📸: Lab 3 for Task 1 (with your Pre-Production Pack), Lab 4 for Task 2 (with your clip), Lab 5 for Task 3 (with your episode).<br><b>Every lab ends with a challenge.</b> The trainer shows a prompt, then you write your own, capture the result and keep it.</div>
<nav aria-label="Labs">{nav}</nav>{skills_html}{''.join(secs)}
<p class="foot">{e(SYNTH)}<br>{e(FOOT)}</p></main><div id="status" role="status" aria-live="polite"></div>
<script>
function flash(m){{var s=document.getElementById('status');s.textContent=m;s.classList.add('on');setTimeout(function(){{s.classList.remove('on')}},1400)}}
function fb(t){{var a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();var ok=false;try{{ok=document.execCommand('copy')}}catch(e){{}}a.remove();return ok}}
document.querySelectorAll('.copy').forEach(function(b){{b.addEventListener('click',function(){{var t=b.closest('.prompt').querySelector('pre').textContent;
var done=function(){{b.textContent='Copied';b.classList.add('done');flash('Copied. Now paste it.');setTimeout(function(){{b.textContent='Copy';b.classList.remove('done')}},1500)}};
var bad=function(){{flash('Copy blocked: select the text and copy it by hand')}};
if(navigator.clipboard&&window.isSecureContext){{navigator.clipboard.writeText(t).then(done,function(){{fb(t)?done():bad()}})}}else{{fb(t)?done():bad()}}}})}});
</script></body></html>"""
    assert page.count("class='copy'") == sum(1 for L in LABS for st in L["steps"] if st.get("prompt")) == n
    return page

ROOT_INDEX = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=prompts/index.html"><title>{e(C.TITLE)}</title></head><body><p><a href="prompts/index.html">Open the Lab Prompts page</a></p></body></html>"""

def main(pdf=True):
    labs = os.path.join(REPO, "labs"); os.makedirs(labs, exist_ok=True)
    for L in LABS:
        d = os.path.join(labs, L["slug"])
        for sub in ("data", "scripts", "outputs"): os.makedirs(os.path.join(d, sub), exist_ok=True)
        open(os.path.join(d, "outputs", ".gitkeep"), "w").close()
        F = M.FILES[L["code"]]
        for name, txt in F["data"].items(): open(os.path.join(d, "data", name), "w", encoding="utf-8", newline="").write(txt)
        for name, txt in F["scripts"].items():
            dst = os.path.join(d, "scripts", name); open(dst, "w", encoding="utf-8").write(txt)
            os.chmod(dst, os.stat(dst).st_mode | stat.S_IXUSR)
        if L.get("skills"):
            shutil.rmtree(os.path.join(d, "skills"), ignore_errors=True)
            for k in L["skills"]:
                shutil.copytree(os.path.join(labs, "skills", k), os.path.join(d, "skills", k), dirs_exist_ok=True, ignore=shutil.ignore_patterns(".DS_Store", "__pycache__"))
        if pdf: to_pdf(lab_html(L), os.path.join(d, f"LAB-{L['code']}-Instructions.pdf"))
        print("built", L["slug"])
    # trainer reference answers, each proved against its lab's checker
    ref = os.path.join(labs, "trainer-reference"); os.makedirs(ref, exist_ok=True)
    slug = {L["code"]: L["slug"] for L in LABS}
    for name, (txt, code, script, want) in M.REFERENCE.items():
        path = os.path.join(ref, name); open(path, "w", encoding="utf-8", newline="").write(txt)
        out = subprocess.run([sys.executable, os.path.join(labs, slug[code], "scripts", script), path], capture_output=True, text=True)
        assert f"RESULT: {want}" in out.stdout, f"{script} rejects the reference {name}:\n{out.stdout}{out.stderr}"
        print(f"  reference {name}: RESULT: {want}")
    for name, txt in M.REFERENCE_TEXT.items(): open(os.path.join(ref, name), "w", encoding="utf-8", newline="").write(txt)
    rr = subprocess.run([sys.executable, os.path.join(labs, slug["06"], "scripts", "retention_report.py"), os.path.join(labs, slug["06"], "data", "analytics-ep1-3.csv")], capture_output=True, text=True)
    assert "RESULT: REPORT DONE" in rr.stdout, rr.stdout + rr.stderr
    open(os.path.join(ref, "retention-report.txt"), "w", encoding="utf-8").write(rr.stdout)
    open(os.path.join(ref, "ABOUT.txt"), "w", encoding="utf-8").write(
        "TRAINER REFERENCE\nCompleted examples of each lab's work product for The Kueh Heiress, for the trainer to demonstrate from and to hand to a stuck learner.\n"
        "Each CSV passes its lab's checker. They are examples, not the only right answers.\n" + M.NOTE + "\n")
    os.makedirs(os.path.join(REPO, "prompts"), exist_ok=True)
    open(os.path.join(REPO, "prompts", "index.html"), "w", encoding="utf-8").write(prompts_page())
    open(os.path.join(REPO, "index.html"), "w", encoding="utf-8").write(ROOT_INDEX)
    md = [os.path.join(r, f) for r, _, fs in os.walk(labs) for f in fs if f.endswith(".md") and f"{os.sep}skills{os.sep}" not in r + os.sep]
    assert not md, f"Markdown files under labs/: {md}"
    print("built prompts/index.html; no Markdown under labs/")

if __name__ == "__main__":
    main(pdf="--no-pdf" not in sys.argv)
