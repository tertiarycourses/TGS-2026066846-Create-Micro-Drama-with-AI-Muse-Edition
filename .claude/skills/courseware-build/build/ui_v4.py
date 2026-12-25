#!/usr/bin/env python3
"""LahLah Drama 0.2 and LahLah Video 1.3: new pictures, page names and buttons, applied to the older demonstration slides and lab steps.
Imported by content_v4 (slides) and labs_v4 (labs). Every rule must match at least once, so an app rename cannot pass unnoticed."""
DR = "LahLah Drama 0.2, a free course app by Tertiary Infotech Academy. The stories are samples; every person is fictional and drawn with AI. Screen captured 25 Dec 2026."
def film(short, limit, name):
    """The hand-off slide: the same page for each tool, with that tool's own button."""
    gpt = short == "ChatGPT"
    return dict(t=f"Download One ZIP, Then Film in {short}", path=f"dr-film-{short.lower()}.png",
        s=f"Every prompt, every face and every place leaves LahLah Drama in one file.",
        steps=[("Open Film the shots", f"It is under 2 Production. In step 2 choose {name}."),
               (f"Press Download everything for {short}", "Unzip it. prompts-ep01.txt has one block per shot."),
               ("Work down the blocks", "'Draw this shot as a picture, then move it with code.' One shot at a time." if gpt else "Attach the pictures in the order of the ATTACH line, paste the prompt, send."),
               ("Save each clip by its name", "The name is in the block: ep01-shot-01.mp4.")],
        label=f"LahLah Drama · Film the shots, {name}", src=DR,
        x=f"Demonstration. In LahLah Drama open Film the shots, under 2 Production, and choose {name} in step 2. Press Download everything for {short} and unzip the file. Inside are the prompts, one block per shot, "
          f"the character set, the location set and the storyboard. Each block names its pictures in order, its length and the file name to save the clip under. {limit}")
FILM = {
 "Muse": film("Muse", "Attach the pictures, Image 1 first, paste the prompt and ask for one clip. Look at it before you send the next. Muse's free plan has a weekly limit, so try one shot before you make them all.", "Meta Muse"),
 "Higgsfield": film("Higgsfield", "In Higgsfield choose video, 9:16 and 480p for a draft, add the pictures as reference images, Image 1 first, paste the prompt, read the price and generate. Prefer one conversation? In Claude with the Higgsfield connector, attach the prompts file and the pictures and ask for a price before anything is made.", "Higgsfield"),
 "ChatGPT": film("ChatGPT", "In ChatGPT choose GPT-6.3 Astra and start a new chat. The screen says that ChatGPT makes video clips only when a video app is connected. This course does not need one: attach the pictures of one shot, paste its prompt and ask ChatGPT to draw the shot as a still and move it with code. "
                     "A connected video app, such as Higgsfield, gives moving people but needs its own paid plan and credits.", "ChatGPT"),
}
SLIDES = {
 "LahLah Drama: a Whole Series in One Window": dict(path="dr-stages.png", src=DR,
    s="Three headings on the left: Pre-Production, Production, Post-Production. The app and this course share one map.",
    steps=[("Pick the series, top left", "The Last Cup is finished. The Kueh Heiress is yours to work on."),
           ("Work down the left side", "1 Pre-Production, 2 Production, 3 Post-Production."),
           ("Read the PASS and FIX labels", "The app checks your plan against this course's rules as you save."),
           ("Watch the strip at the bottom", "Every shot of the open episode, in order, with its length.")],
    x="Demonstration. LahLah Drama holds a whole series in one window, and the left side is the map of this course. 1 Pre-Production holds the episodes, the character set, the location set, the scripts, the shots, the storyboard, the prompts and the check. "
      "2 Production is where you film the shots. 3 Post-Production hands the episode to LahLah Video. The strip along the bottom shows every shot of the open episode. The Last Cup is a finished six-episode sample "
      "you can learn from; The Kueh Heiress is the series you will build. You do not need an AI account to use the app: choose the writer called Practice (no AI) and bring in your own files."),
 "Bring the Bible into LahLah Drama and Let It Check": dict(path="dr-story-import.png", src=DR),
 "See the Season: Tension Never Drops": dict(path="dr-plan-crop.png", src=DR),
 "Bring In the Script: the App Counts the Words": dict(path="dr-script-crop.png", src=DR),
 "Bring In the Shot List: One Row, One Shot": dict(path="dr-shots-crop.png", src=DR),
 "See the Storyboard Before You Film": dict(path="dr-storyboard-crop.png", src=DR),
 "The Character Sheet: Front Without the Head, Back, Face Close-Up": dict(path="dr-characters-crop.png", src=DR, label="LahLah Drama · Character Set, The Last Cup",
    x_sub=("The screen shows two finished sheets in LahLah Drama: Rachel Seah and Marcus Thio, two characters of the sample series The Last Cup. Both were drawn with AI and both people are fictional. ",
           "The screen shows the Character Set page of LahLah Drama. Rachel Seah of the sample series The Last Cup has a finished sheet, with the prompt that drew it beside the picture. She is fictional and was drawn with AI. ")),
 "Props and Places Get Sheets Too": dict(path="dr-four-places.png", src=DR, label="The Last Cup · four places drawn in LahLah Drama"),
 "Your Shot List Is Already a Set of Prompts": dict(path="dr-prompts-crop.png", src=DR,
    steps=[("Open Prompts", "Press Build the prompts, or Rebuild from the shot list."),
           ("Find the five parts", "Shot type, subject, action, lighting, style. Then audio and avoid."),
           ("Look at the first two lines", "Length, shape, and which picture is which. The app writes them."),
           ("Read before you film", "The app writes a draft. You decide if it says what you mean.")]),
 "Change ONE Part, and the App Keeps the History": dict(path="dr-change-one.png", src=DR,
    steps=[("Add the first clip", "The change box opens under a prompt once a clip is in."),
           ("Choose one part, rewrite it", "Action, lighting, and so on. The look words stay locked."),
           ("Press Save this one change", "Your Prompt Log builds itself."),
           ("Film it again and compare", "Keep the better one and write down why.")]),
 "Give Each Clip Its Shot Name and Add Them All at Once": dict(path="dr-addclips.png", src=DR, label="LahLah Drama · Film the shots, step 3, The Kueh Heiress",
    step_sub=("Open Export, step 3, Choose clips", "Film the shots, step 3, Choose clips"), x_sub=("In LahLah Drama press Export, go to step 3 and choose", "In LahLah Drama open Film the shots, go to step 3 and choose")),
 "One Button from LahLah Drama to LahLah Video": dict(path="dr-edit-publish.png", src=DR, label="LahLah Drama · Edit and publish",
    steps=[("Open LahLah Video first", "Settings, then API, and switch on Allow API control. You do this once."),
           ("In LahLah Drama open Edit and publish", "It is under 3 Post-Production. Step 1 counts your clips."),
           ("Press Open episode 1 in LahLah Video", "The project opens on the timeline at its planned length."),
           ("No connection?", "In LahLah Video: File, Open edit… and choose lahlah-edit.json from the export folder.")]),
 "Write the Caption Once, Where You Export": dict(src="LahLah Video, the free course editor by Tertiary Infotech Academy. Screen captured 25 Dec 2026.",
    step_sub=("Press Export for TikTok", "Press Export and open TikTok")),
 "Four Ways Out: Post It, or Keep Every MP4": dict(t="Five Ways Out: Post It, or Keep Every MP4",
    s="Whichever way you choose, you look at the file and press the last button yourself.",
    body=[("YouTube, Shorts", "Uploads it after a one-time set-up, or opens YouTube Studio and shows you the file", "Check the title. Start with Unlisted or Private", "Tick altered or synthetic content"),
          ("TikTok", "Makes the MP4, copies your caption, opens the upload page", "Drag the file in, paste the caption, press Post", "Switch on AI-generated content"),
          ("Instagram Reels", "Makes the MP4, copies your caption, opens Instagram", "Press Create, drag the file in, share", "Add the AI label"),
          ("All three at once", "Sends one file through the posting service your organisation has set up", "Read the summary, then press Publish", "Open each post and check its label"),
          ("Every MP4", "Saves one MP4 for each episode project", "Export each episode; keep them in one folder with the captions", "Note it in your publishing pack")],
    src="LahLah Video README and Export window, 25 Dec 2026. Platform labels: YouTube Help, TikTok Support; check the upload page on the day.",
    x_sub=("There are four ways out of the editor.", "There are five ways out of the editor."),
    x_sub2=("If you want the files and nothing else,", "'All three at once' sends one file to YouTube, TikTok and Instagram through a posting service. Your organisation needs an account with that service, and the class does not use it. If you want the files and nothing else,")),
}
LABS = [("look at the five destinations", "read the destinations"),
        ("press Export, go to step 3, Add the finished clips, and press Choose clips", "open Film the shots, go to step 3, Add the finished clips, and press Choose clips"),
        ("press Export, go to step 4 and press Open episode 1 in LahLah Video", "open Edit and publish, under 3 Post-Production, and press Open episode 1 in LahLah Video")]

def slides(mods, tool):
    """Update the older slides in place. FILM replaces the edition's hand-off slide, whatever its title was."""
    rows = [sp for m in mods.values() for q in ("A", "B", "DEMO1", "DEMO2") for sp in getattr(m, q)]
    by = {sp["t"]: sp for sp in rows}
    for t, u in SLIDES.items():
        u = dict(u); sp = by[t]
        for key, field in (("x_sub", "x"), ("x_sub2", "x")):
            if key in u:
                a, b = u.pop(key); assert a in sp[field], (t, a[:50]); sp[field] = sp[field].replace(a, b)
        if "step_sub" in u:
            a, b = u.pop("step_sub"); assert any(h == a for h, _ in sp["steps"]), t; sp["steps"] = [(b if h == a else h, d) for h, d in sp["steps"]]
        sp.update(u)
    if tool != "Muse": by["Give Each Clip Its Shot Name and Add Them All at Once"]["path"] = f"dr-addclips-{tool.lower()}.png"      # the tool chosen on the page is this edition's tool
    f = [sp for sp in rows if sp["t"].startswith("Save One ZIP, Then Film in")]; assert len(f) == 1
    f[0].update(FILM[tool])

def labs(LABS_):
    def walk(o, a, b):
        if isinstance(o, str): return o.replace(a, b)
        if isinstance(o, dict):
            for k in list(o): o[k] = walk(o[k], a, b)
            return o
        if isinstance(o, list):
            o[:] = [walk(x, a, b) for x in o]; return o
        return tuple(walk(x, a, b) for x in o) if isinstance(o, tuple) else o
    for a, b in LABS:
        assert a in repr(LABS_), a; walk(LABS_, a, b)
    left = [w for w in ("ZIP. The button", "Save the Muse ZIP", "Save the ChatGPT ZIP", "Character Sets") if w in repr(LABS_)]
    assert not left, left
