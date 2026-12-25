"""Version 3 admin slides, shared by the three editions (24 Dec 2026): the whole path on one slide, installing the two course apps,
how every lab runs (demo, challenge, capture, upload) and what each learner hands in. Edition differences come from tool_v3.TOOL only."""
import course_data as C
from tool_v3 import TOOL as T
from ccdeck import flow, cards, table, text, notes, TEAL

def _last(D): return D.prs.slides[len(D.prs.slides) - 1]

def path(D):
    table(D, "Your toolkit", "Three Topics, Three Tools: What Goes In, What Comes Out", ["", "Topic 1 · Pre-Production", "Topic 2 · Production", "Topic 3 · Post-Production"], [
        ("Software", "LahLah Drama", C.STAGES[1]["software"], "LahLah Video"),
        ("Goes in", "The client's brief", "The Pre-Production Pack", "The clips, named shot by shot"),
        ("You do", "Story, script and shot list; the character set, the location set and one prompt for every shot", "Attach the pictures, paste the prompt, judge the clip, change one thing", "Stitch, cut, sound, captions, quality check, cover and credits"),
        ("Comes out", "One pack: a prompt, a face and a place for every shot", "One accepted clip for every shot, and a voice for every line", "A finished episode for YouTube, Instagram and TikTok"),
        ("Practical Exam", "Task 1 · Lab 3", "Task 2 · Lab 4", "Task 3 · Lab 5")],
        sub=T["admin_sub"], colw=[1.6, 3.6, 3.5, 3.4], tipt="Tools change monthly. The method does not: write to the format, prompt in five parts, cut for the thumb, read the curve.")
    notes(_last(D), "This is the route for the two days, and the three words to remember: Pre-Production, Production, Post-Production. Read the table down one column at a time: what comes out of one topic goes into the next. LahLah Drama plans the series, " + T["name"] + " makes the shots, LahLah Video edits them, and the finished episode is saved as an MP4 or taken to a platform. "
          "The two LahLah apps are free, run on the learner's own computer and pass the episode across with one button, so nobody rebuilds a timeline by hand. " + T["admin_notes"])

def install(D):
    cards(D, "Your toolkit", "Install Both Course Apps Before Lab 1", [
        ("LahLah Drama", "Plans the series. Mac or Windows, free, no account. Set Writer to Practice (no AI) and it costs nothing.", "book"),
        ("LahLah Video", "Edits the episode. Mac or Windows, free, no account. Your video stays on your computer.", "film"),
        (T["account_t"], T["account_d"], "wand"),
        ("First open on a Mac", "Drag the app into Applications and open it. Blocked? System Settings, Privacy & Security, Open Anyway.", "lock"),
        ("First open on Windows", "Blue box? Click More info, then Run anyway. The apps are safe; Windows has not met them yet.", "alert"),
        ("Join the two apps", "In LahLah Video: Settings, API, switch on Allow API control. Once is enough.", "handshake")], cols=3, bottom=5.75)
    s = _last(D)
    for y, name, url in ((5.95, "LahLah Drama", C.GET_DRAMA_PAGE), (6.32, "LahLah Video", C.GET_VIDEO_PAGE)):
        lk = text(s, 0.6, y, 12.1, 0.36, f"{name}:  {url}", 13.5, TEAL, bold=True, autofit=False)
        lk.click_action.hyperlink.address = url
    notes(s, "Do this before Day 1, through the joining instructions. The download links for each computer are in the Learner Guide, Tools and Set-up. Check: open LahLah Drama, choose The Last Cup at the top left, open Storyboard. "
             "If the pictures appear, the app works. LahLah Drama is not signed yet, so a Mac asks for Open Anyway the first time. A learner who cannot install either app pairs with a neighbour for Labs 2 to 4 and uses CapCut in Lab 5.")

def pattern(D):
    flow(D, "Roadmap · Hands-on", "Demo, Challenge, Capture, Upload: How Every Lab Runs", [
        ("play", "Prompt demo", "Your trainer builds one prompt on The Last Cup and shows what each line does."),
        ("tool", "Follow the steps", "You work the same step on The Kueh Heiress with the prompts we give you."),
        ("pen", "Your challenge", "Now write your own prompt. You get a frame and four must-haves, not an answer."),
        ("camera", "Capture", "One screenshot: your prompt beside the result it made."),
        ("send", "Upload", "Keep the file. The pack from Lab 3, the clip from Lab 4 and the episode from Lab 5 go to the LMS with your Practical Exam.")],
        sub="Same five moves in all six labs. The challenge is the part that counts.")
    notes(_last(D), "Explain the pattern once and point back to it in every lab. The dark slide in each lab is the challenge. Do not show learners your own version of the challenge prompt: the Practical Exam asks for a prompt they wrote themselves.")

def uploads(D):
    table(D, "Assessment", "What You Capture and What You Upload", ["Task", "From", "One screenshot of", "Also upload"], [
        ("Task 1 · Pre-Production", "Lab 3", "The Pre-Production check in LahLah Drama", "Your pack: pre-production-pack.pdf"),
        ("Task 2 · Production", "Lab 4", "Your own prompt and Prompt Log beside the clip it made", "That clip: ep01-shot-NN.mp4"),
        ("Task 3 · Post-Production", "Lab 5", "Your LahLah Video timeline with the finished episode in the preview", "The episode: kueh-heiress-ep1.mp4")],
        sub="Practical Exam: three tasks, one for each topic. Three screenshots go into the paper; three files go to the LMS with it.", colw=[2.7, 0.9, 4.7, 3.8],
        tipt="File too big for the LMS? Put it in your own Google Drive or on YouTube as Unlisted, and paste the link into the paper.")
    notes(_last(D), "Tell learners on Day 1 what they will hand in, so they keep the files. There is one task for each topic. Check a shared link opens in a private browser window before the exam ends: an assessor who cannot open the video cannot mark it.")
