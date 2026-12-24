"""Version 3 layer for the six labs, shared by the three editions (24 Dec 2026): the LahLah Drama and LahLah Video steps, and the
own-prompt challenge (write your own prompt, capture the result, upload it). Called at the end of data_labs.py: labs_v3.extend(LABS).
What differs between editions comes from tool_v3.TOOL only."""
from tool_v3 import TOOL as T

LD = "LahLah Drama"; LV = "LahLah Video"
FALLBACK = "If the LMS refuses the file size, put the video in your own Google Drive or on YouTube as Unlisted and paste the link into the paper."

def _at(L, start): return next(i for i, s in enumerate(L["steps"]) if s["title"].startswith(start))

def extend(LABS):
    l1, l2, l3, l4, l5, l6 = LABS
    # ------------------------------------------------------------------ Lab 1
    l1["prereq"] = list(l1.get("prereq", [])) + [
        f"Install both course apps, {LD} and {LV} (free; the download links are in the Tools and Set-up section of the Learner Guide). Open each one once.",
        f"No episode to hand? Open {LD}, choose The Last Cup at the top left, then Storyboard, and tear down Episode 1 from its pictures."]
    l1["own_prompt"] = dict(title="One Opening, Two Genres",
        task="Write your own prompt that tells the opening of The Kueh Heiress in two genres. Change the genre and nothing else.",
        frame="ROLE: You are …\nOBJECT AND PLACE: a dented biscuit tin in …\nGENRE A: …      GENRE B: …\nFOR EACH GIVE: first frame, first line (… words or fewer), open question, light and sound\nKEEP THE SAME IN BOTH: …\nDO NOT: …",
        must=["Two genres named", "A limit on the length of each line", "One thing that stays the same in both", "At least one 'do not'"],
        capture="Your prompt and the two openings on one screen: outputs/my-capture-lab1.png.",
        upload="Save the prompt as outputs/my-prompt-lab1.txt and bring both to the debrief.")
    # ------------------------------------------------------------------ Lab 2
    l2["tools"] += f" · {LD}"
    i = _at(l2, "Stress-test the arc")
    l2["steps"].insert(i, dict(title=f"Bring the bible into {LD}",
        body=f"Open {LD} and choose The Kueh Heiress at the top left. Set Writer to Practice (no AI): you already have your text. Go to Episodes, then Story and characters, and press Import series-bible.csv. "
             "Choose outputs/series-bible.csv. Then open Episode plan and look at the tension bars.",
        expect="Story and characters shows PASS, and the six bars climb without a dip. If you see FIX, read the line beside it, correct your CSV or the box on screen, and save."))
    l2["steps"][_at(l2, "Stress-test the arc")]["expect"] = ("RESULT: ARC OK from the script, or PASS on the Episode plan page. Then rewrite the weakest cliffhanger yourself, in your own words, and save it in the app too.")
    l2["deliverables"].insert(1, f"The same bible in {LD}, with PASS on Story and characters and on Episode plan")
    l2["trouble"] = [(f"{LD} will not open on a Mac", "System Settings, Privacy & Security, scroll down, Open Anyway. On Windows: More info, then Run anyway."),
                     *l2["trouble"]]
    l2["own_prompt"] = dict(title="Three Endings for One Episode",
        task="Choose the episode of yours with the weakest ending. Write your own prompt that asks for three endings of three different kinds.",
        frame="ROLE: You are …\nSERIES IN ONE LINE: …\nEPISODE … SO FAR: …\nWRITE THREE ENDINGS: a …, a … and a …\nFOR EACH GIVE: last frame, last line (… words or fewer), open question, first frame of the next episode\nRULES: no …, no …\nDo not choose for me.",
        must=["Three different kinds of ending", "The story so far, in your words", "A last frame a camera can see", "'Do not choose for me'"],
        capture="Your prompt and the three endings on one screen: outputs/my-capture-lab2.png.",
        upload="Put the ending you chose into your bible, in your own words. Save the prompt as outputs/my-prompt-lab2.txt.")
    # ------------------------------------------------------------------ Lab 3
    l3["tools"] += f" · {LD}"
    l3["steps"].append(dict(title=f"Load Episode 1 into {LD} and see the storyboard",
        body="In LahLah Drama open Scripts. In Outline press Import CSV and choose beat-sheet.csv. In Script press Import script.txt and choose script-ep1.txt. Open Shots, press Import CSV and choose shot-list.csv. "
             "Then open Storyboard and press Generate storyboard with the practice writer. It costs nothing and uses no AI account.",
        expect="PASS on Outline, Script and Shots, and one storyboard panel for every shot. Cover the captions and read the panels in order. Change any row that is unclear, in Shots, and build the board again."))
    l3["deliverables"].insert(3, f"Episode 1 loaded in {LD}: outline, script, shots and storyboard, all PASS")
    l3["trouble"].append((f"{LD} says a column is missing", "Compare your first row with data/shot-list-template.csv. The nine column names must match exactly; ask your assistant to return the table with those names."))
    l3["own_prompt"] = dict(title="Rescue Your Weakest Shot",
        task="Find the row of your shot list your partner could not act out. Write your own prompt that turns it into one filmable shot.",
        frame="ROLE: You are a storyboard artist for …\nWEAK ROW: '…'\nREWRITE IT AS ONE SHOT OF … SECONDS OR LESS\nRETURN: size and angle, who, one action, where they look, light, last frame\nALSO: the shot before it and the shot after it\nRULES: no …, no …",
        must=["Your own weak row, quoted", "One person and one action", "Where the person looks", "The shot before and the shot after"],
        capture="Your prompt beside the old row and the new row: outputs/my-capture-lab3.png.",
        upload="Replace the row in your shot list and in LahLah Drama. Save the prompt as outputs/my-prompt-lab3.txt.")
    # ------------------------------------------------------------------ Lab 4
    l4["tools"] = f"{LD} for the prompts · " + l4["tools"]
    l4["prereq"].insert(1, f"Time plan for 35 minutes: prompts from {LD} 2, sheets and the empty shop 8, Shot 1, one change and its clip 7, one character shot 5, your own prompt 7, voice 3, clips into {LD} 3. Start the next picture or clip while you judge the last one. Short of time? Use the trainer's sheets from labs/trainer-reference/ and start at Shot 1.")
    l4["steps"].insert(0, dict(title=f"Get your prompts out of {LD}", **T["lab4_start"]))
    for st in l4["steps"]: st.pop("shot", None)
    l4["steps"].append(dict(title=f"Put the clips back into {LD}",
        body=f"Name each clip by its episode and shot: ep01-shot-01.mp4, ep01-shot-06.mp4 and so on. In {LD} press Export, go to step 3, Add the finished clips, and press Choose clips. Select them all together. "
             f"Set Made with to {T['made_with']} and press Add clips.",
        expect="The line reads '4 of 4 clips are in', or your own number. A shot without a clip keeps its storyboard picture, so you can still edit the whole episode in Lab 5."))
    l4["deliverables"][-1] = "Practical Exam Task 3: a screenshot of your own prompt and Prompt Log beside the clip it made, and the clip itself (MP4)"
    l4["flow"][1] = ("user", "Sheets and shop", "Make Mei Lin, the tin and the empty shop once; reuse them in every shot.", "ai")
    l4["flow"][0] = ("file", "Prompts from the app", f"{LD} writes a five-part draft for every shot.", "ai")
    l4["flow"][4] = ("chat", "Voice, then collect", f"One voice per character; clips named and added to {LD}.", "you")
    l4["check"] = ("prompt_log_check.py prints RESULT: PROMPT LOG OK, and your own prompt has made a clip that matches its row. Take the Practical Exam Task 3 screenshot now and keep the MP4.")
    l4["own_prompt"] = dict(title="Write the Prompt, Make the Clip", pp="Practical Exam Task 3",
        task="Pick a 'generate' shot nobody has written for you (Shot 2 or Shot 4). Write the whole prompt yourself, make the clip, change one part, make it again.",
        frame="REFERENCES: Image 1 is …, Image 2 is …\nSHOT TYPE: …, vertical 9:16\nSUBJECT: … (your four fixed look words)\nACTION: … (one verb)\nLIGHTING: … from …\nSTYLE: …\nCAST: …, and nobody else\nAUDIO: …\nAVOID: …",
        must=["All five parts, in your own words", "The same look words as the sheet", "One action, and who is in frame", "Two versions with ONE change logged"],
        capture="One screenshot: your prompt and Prompt Log beside the clip it made. This is your Practical Exam Task 3 evidence.",
        upload="Keep the clip as ep01-shot-NN.mp4. You upload it to the LMS with your Practical Exam.")
    # ------------------------------------------------------------------ Lab 5
    l5["tools"] = f"{LD} and {LV} (the course route) · CapCut desktop" + T["lab5_tools"] + " as a second choice · headphones"
    l5["human"] = "You choose every cut point. The app lines the shots up; you decide when each one ends."
    l5["deliverables"][-1] = "Practical Exam Task 4: a screenshot of your LahLah Video timeline with the episode in the preview, and the exported episode (MP4)"
    l5["prereq"][1] = f"{LV} open, with Settings, API, Allow API control switched on; headphones connected."
    l5["flow"][0] = ("layers", "Assemble", f"One button in {LD} puts every shot on the timeline in order.", "ai")
    l5["flow"][4] = ("chat", "Caption and export", "Check the captions, add the end card, export 1080x1920.", "you")
    s = l5["steps"]
    s[0] = dict(title=f"Send Episode 1 to {LV}",
        body=f"Open {LV} first. In {LD} press Export, go to step 4 and press Open episode 1 in LahLah Video. The shots arrive in order at their planned length, with the captions from your script and the end card. "
             "If the two apps do not connect, use File, Open edit… in LahLah Video and choose lahlah-edit.json from the export folder. Add your voice files on the Voice-over track. Play the episode once without touching it. "
             "Using CapCut instead? New project, Ratio 9:16, import everything in outputs/assets/ and drop the shots on the timeline in shot-list order.",
        expect="A 9:16 timeline with 6 to 8 shots in story order and captions above them. A shot you did not film shows its picture.")
    s[_at(l5, "Tighten")]["body"] = s[_at(l5, "Tighten")]["body"].replace("Trim each clip to its planned length from the shot list.",
        "Drag the edges of each clip, or press S to split, until every shot ends on its beat.")
    k = _at(l5, "Mix the sound"); assert "Add music last" in s[k]["body"]
    s[k]["body"] = s[k]["body"].replace("Add music last", "Add music last (in LahLah Video, Built-in has a free lo-fi loop: press Add a calm lo-fi loop to the Music track; or use a track you have the right to use)")
    k = _at(l5, "Finish it like a series"); s[k]["prompt"] = s[k]["prompt"].replace("how to do it in CapCut", "how to do it in LahLah Video")
    s[k]["body"] = s[k]["body"].replace("1) Freeze the last frame on Mei Lin's face for 1 to 2 seconds and drain the colour to black and white.",
        "1) Right-click the last shot on Mei Lin's face, choose freeze frame for 1 to 2 seconds, and give it the Noir look.").replace("mark it with a white flash in and out", "mark it with a Flash transition in and out")
    k = _at(l5, "Caption, title and export")
    s[k] = dict(title="Check the captions, add the end card and export", where=LV, shot=False,
        body="Open Captions and play the episode. Move any caption that does not land on its first word, and shorten any that needs more than two lines. Keep them clear of the top 10% and the bottom 20% of the frame. "
             "Type the sale notice and the end card with Text: 'EP 2 · TOMORROW 8PM'. Press Export, choose Download MP4, 1080p and 30 frames per second, and name it kueh-heiress-ep1.mp4. Copy the file into outputs/.",
        expect="A 55 to 65 second vertical MP4 that plays with captions on a phone held upright. It is saved in Movies/LahLah Video (Mac) or Videos\\LahLah Video (Windows).")
    for st in s: st.pop("shot", None)
    l5["check"] = "edit_check.py prints RESULT: EDIT OK. Take the Practical Exam Task 4 screenshot now: your LahLah Video timeline with the episode in the preview. Keep the exported MP4."
    l5["trouble"] = [(a, b) for a, b in l5["trouble"] if a not in ("Auto captions spell 'ondeh' wrongly", "CapCut is not installed")]
    l5["trouble"].insert(0, ("The button cannot find LahLah Video", "Open LahLah Video, then Settings, API, Allow API control. Or use File, Open edit… and choose lahlah-edit.json."))
    l5["trouble"].insert(1, ("LahLah Video will not install", "Use CapCut desktop or capcut.com with the same steps, or pair with a neighbour. Your screenshot then shows the CapCut timeline."))
    l5["own_prompt"] = dict(title="Fill the Gap in Your Own Cut", pp="Practical Exam Task 4",
        task="Watch your cut and find the weakest join. Write your own prompt for one 3 to 5-second cutaway that hides it, make it, and drop it into the timeline.",
        frame="BEFORE THE JOIN: …\nAFTER THE JOIN: …\nTHE PROBLEM: …\n\nSHOT TYPE: insert, …, vertical 9:16\nSUBJECT: … (an object from this scene, no faces)\nACTION: …\nLIGHTING: the same as …\nSTYLE: …\nAVOID: …",
        must=["Both sides of the join described", "An object from your scene, no faces", "The same light as its neighbours", "A line in the edit decision list saying why"],
        capture="Your LahLah Video timeline with the new shot in place and the episode in the preview. This is your Practical Exam Task 4 evidence.",
        upload="Export the finished episode as kueh-heiress-ep1.mp4. You upload it to the LMS with your Practical Exam. No clips left? Use a still with a slow zoom.")
    # ------------------------------------------------------------------ Lab 6
    l6["tools"] += f" · {LV}"
    i = _at(l6, "Write the publishing pack")
    l6["steps"].insert(i + 1, dict(title="Rehearse the upload, and stop before Post",
        body=f"In {LV} press Export and look at the five destinations. Choose TikTok or Instagram Reels and paste the caption from your publishing pack. Read what the app will do for you and what you must do yourself, then close the window. "
             "Do not post in class: Ondeh Days has not approved the episode.",
        expect="You can say which platform needs you to drag the file in, where the AI label is switched on, and which folder your MP4 is in."))
    l6["own_prompt"] = dict(title="A Cover That Wins the Tap",
        task="Write your own prompt for the 9:16 cover of Episode 1. One moment, one face or object, one title.",
        frame="VERTICAL 9:16 COVER for a series called …\nMOMENT: …\nSUBJECT: … (look words from the sheet)\nOBJECT: …\nLIGHT: …\nTITLE: …, size and position …\nKEEP CLEAR: the top 10% and the bottom 20%\nAVOID: …",
        must=["The loudest moment of the episode", "Look words from the character sheet", "Where the title goes", "The areas the app covers, kept clear"],
        capture="Your prompt beside the cover, shrunk to the size of a stamp: outputs/my-capture-lab6.png.",
        upload="Save the cover as outputs/cover-ep1.png and the prompt as outputs/my-prompt-lab6.txt.")
    for n, short in T["tools_short"].items(): LABS[n - 1]["tools_short"] = short      # the lab intro slide has room for one line
    for L in LABS:
        c = L["own_prompt"]
        assert {"title", "task", "frame", "must", "capture", "upload"} <= set(c) and len(c["must"]) == 4, L["num"]
