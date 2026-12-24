"""Version 3 admin slides, shared by the three editions (24 Dec 2026): the whole path on one slide, installing the two course apps,
how every lab runs (demo, challenge, capture, upload) and what each learner hands in. Edition differences come from tool_v3.TOOL only."""
import course_data as C
from tool_v3 import TOOL as T
from ccdeck import flow, cards, table, text, notes, TEAL

def _last(D): return D.prs.slides[len(D.prs.slides) - 1]

def path(D):
    flow(D, "Your toolkit", "Plan, Film, Edit, Publish: One Path for Every Episode", [
        ("book", "Plan", "LahLah Drama holds the story, the episodes, the shots and the prompts."),
        ("wand", "Film", T["admin_film"]),
        ("folder", "Collect", "Add the clips back in LahLah Drama. Their names tell it which shot is which."),
        ("film", "Edit", "One button opens the episode in LahLah Video, clips in order, captions on."),
        ("rocket", "Publish", "Save the MP4, or go on to YouTube, TikTok or Instagram.")],
        sub=T["admin_sub"], tipt="Tools change monthly. The method does not: write to the format, prompt in five parts, cut for the thumb, read the curve.")
    notes(_last(D), "This is the route for the two days. LahLah Drama plans the series, " + T["name"] + " makes the shots, LahLah Video edits them, and the finished episode is saved as an MP4 or taken to a platform. "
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
        ("send", "Upload", "Keep the video file. Labs 4 and 5 go to the LMS with your Practical Exam.")],
        sub="Same five moves in all six labs. The challenge is the part that counts.")
    notes(_last(D), "Explain the pattern once and point back to it in every lab. The dark slide in each lab is the challenge. Do not show learners your own version of the challenge prompt: the Practical Exam asks for a prompt they wrote themselves.")

def uploads(D):
    table(D, "Assessment", "What You Capture and What You Upload", ["Task", "From", "One screenshot of", "Also upload"], [
        ("Task 1", "Lab 2", "Your series bible: logline, three characters, six-episode arc", "Nothing more"),
        ("Task 2", "Lab 3", "Your Episode 1 shot list with timing and coverage", "Nothing more"),
        ("Task 3", "Lab 4", "Your own prompt and Prompt Log beside the clip it made", "That clip: ep01-shot-NN.mp4"),
        ("Task 4", "Lab 5", "Your editing timeline with the finished episode in the preview", "The episode: kueh-heiress-ep1.mp4")],
        sub="Practical Exam. Four screenshots go into the paper. Two videos go to the LMS with it.", colw=[1.2, 1.2, 5.9, 3.8],
        tipt="File too big for the LMS? Put it in your own Google Drive or on YouTube as Unlisted, and paste the link into the paper.")
    notes(_last(D), "Tell learners on Day 1 what they will hand in, so they keep the files. Check a shared link opens in a private browser window before the exam ends: an assessor who cannot open the video cannot mark it.")
