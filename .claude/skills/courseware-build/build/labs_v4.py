"""Version 4 layer for the six labs, shared by the three editions (25 Dec 2026): the course is three topics.
Lab 3 becomes the Pre-Production capstone: the character sheet, the prop sheet and the empty shop move here from Lab 4, and the lab ends
with one prompt for every shot and the Pre-Production Pack. Lab 4 (Production) starts from that pack and only films. Lab 5 adds the quality
check, Lab 6 the finished series (cover, credits, episodes). Called at the end of data_labs.py, after labs_v3.extend(LABS)."""
from tool_v3 import TOOL as T
import course_data as C, ui_v4

LD = "LahLah Drama"; LV = "LahLah Video"
def _at(L, start): return next(i for i, s in enumerate(L["steps"]) if s["title"].startswith(start))

def extend(LABS):
    l1, l2, l3, l4, l5, l6 = LABS
    n_steps = sum(len(L["steps"]) for L in LABS)
    for L in LABS:
        s = C.stage_of(L["num"]); L["topic_label"] = C.UNIT_LABEL[L["num"]]; L["stage"] = s["title"]
    l1["minutes"], l2["minutes"], l3["minutes"] = 25, 30, 45
    # ------------------------------------------------------------------ Lab 2: part of the pack, no longer an exam task of its own
    l2.pop("shot", None)
    for st in l2["steps"]: st.pop("shot", None)
    l2["deliverables"] = [d for d in l2["deliverables"] if not d.startswith("Practical Exam")] + ["Part 1 of your Pre-Production Pack: story, characters and arc, all in LahLah Drama"]
    l2["check"] = "arc_check.py prints RESULT: ARC OK, or Episode plan shows PASS in LahLah Drama. The bible goes into your Pre-Production Pack in Lab 3."
    # ------------------------------------------------------------------ Lab 3: the Pre-Production Pack
    a = _at(l4, "Generate the character sheet"); b = _at(l4, "Generate Shot 1")
    sheets = l4["steps"][a:b]; del l4["steps"][a:b]
    assert [s["title"].split(" for ")[0] for s in sheets] == ["Generate the character sheet", "Generate the prop sheet", "Generate the shop backplate"]
    sheets[0]["title"] = "Start the character set: one sheet for Mei Lin"
    sheets[0]["expect"] += f" Add it to Mei Lin in {LD}. Time left? Make a sheet for Darren the same way: he is in Shot 4."
    sheets[1]["title"] = "Add the prop everybody looks at: the tin"
    sheets[2]["title"] = "Make the location set: the empty shop at night"
    sheets[2]["expect"] += f" Add it to the shop in {LD}."
    board = l3["steps"].pop(_at(l3, "Storyboard the shots"))      # the CSV storyboard is optional now: the app draws the board
    l3["steps"] += sheets
    l3["steps"].append(dict(title="Write one clear prompt for every shot",
        body=f"In {LD} open Prompts and press Rebuild from the shot list. Every shot you film with AI has a card: the prompt, the pictures to attach in order, and the name for the clip. Read each card. A vague line is fixed where it comes from: ACTION and SUBJECT in Shots, the look words in Story and characters, LIGHTING with the place. Then press Rebuild from the shot list again. "
             "The card already says which picture is which: Image 1 is the person, Image 2 is the place. When a shot shows the tin, write one more line for it: Image 3 is the tin. Keep its shape, its dent and its label the same.",
        expect="One prompt for every shot marked generate, each with five parts and the pictures it needs. The other shots have a prompt for a still picture and the words to type over it. Read one aloud to your partner. If they ask a question, the answer belongs in the prompt."))
    l3["steps"].append(dict(title="Run the Pre-Production check and save your pack", shot=True,
        body=f"In {LD} open the Pre-Production check. Fix every line that is not a pass. Then press Download the Pre-Production Pack (PDF) and copy the file into outputs/ as pre-production-pack.pdf.",
        expect="Story, script, shot list, character set, location set and prompts all pass, and the PDF opens. That screen is your Practical Exam Task 1 screenshot; the PDF is the file you upload."))
    for st in l3["steps"][:-1]: st.pop("shot", None)
    l3.update(title="The Pre-Production Pack: a Prompt, a Face and a Place for Every Shot", short="Pre-Production Pack", shot="Practical Exam Task 1", lo="LO2, LO3, LO4", paradigm="Script, sets, prompts",
        goal="Finish pre-production: the Episode 1 script and shot list, a character set, a location set and one clear prompt for every shot.",
        scenario="Tomorrow you film. Tonight nothing may be undecided. You write Episode 1 with a hook in 3 seconds, a turn by the half-way mark and a cliffhanger, list its shots, then make the pictures that keep Mei Lin, "
                 "the tin and the shop the same in every clip. You leave with a prompt for every shot and one file that holds it all.",
        human="You cut the lines, choose what is filmed and approve every picture. The assistant drafts, counts and draws.",
        deliverables=["outputs/beat-sheet.csv, script-ep1.txt and shot-list.csv: Episode 1 on paper",
                      "Character set: outputs/assets/MeiLinSheet.png (and Darren, if time allows) with the prop sheet TinSheet.png",
                      "Location set: outputs/assets/ShopNight.png",
                      f"One five-part prompt in {LD} for every shot marked generate",
                      "Practical Exam Task 1: a screenshot of the Pre-Production check, and the pack itself (outputs/pre-production-pack.pdf)"],
        flow=[("clock", "Beats and script", "Five beats in 60 seconds; 90 words or fewer.", "ai"),
              ("camera", "Shot list", f"One row per shot, checked, then loaded into {LD}.", "you"),
              ("users", "Character set", "Mei Lin and the tin, each on one sheet.", "ai"),
              ("store", "Location set", "The empty shop at night, once, for every shot.", "ai"),
              ("wand", "Prompts and pack", "One prompt per shot; run the check; save the PDF.", "you")],
        verify=["The script is 90 words or fewer, with a hook in 3 seconds, a turn near the middle and a cliffhanger.",
                "Every shot has one character, one action and a coverage decision; readable text is left for the editor.",
                "The character sheet shows ONE face, and the empty shop shows nobody.",
                "Every shot marked generate has a five-part prompt that names its pictures.",
                f"The Pre-Production check in {LD} passes, and the PDF opens."],
        check="Every line of the Pre-Production check passes. Take the Practical Exam Task 1 screenshot now and keep pre-production-pack.pdf.")
    l3["skills"] = list(l3["skills"]) + [k for k in l4["skills"] if "reference" in k]
    l3["prereq"].insert(1, "Time plan for 45 minutes: beats 4, script 5, shot list and check 8, load Episode 1 into " + LD + " 4, character sheet 5, tin 3, empty shop 4, prompts 6, your own prompt 4, check and pack 2. Start the next picture while you judge the last one. Short of time? Use the sheets in labs/trainer-reference/.")
    l3["prereq"].append(T["lab3_signin"])
    l3["trouble"] += [("A face appears on the headless body", "Make the sheet again with 'NO head' repeated in Panel 1. Two faces on one sheet give you two different women."),
                      ("Somebody is standing in the empty shop", "Add 'No people, no reflections of people' and make it again. A person in the room turns up in every shot."),
                      ("The check says a picture is missing", "Open that shot. Either add the sheet to the character or the place, or change the shot to imply.")]
    l3["challenge"] = "Sketch a six-frame storyboard on paper: one 9:16 box per shot, stick figures allowed. Mark where the caption sits in each frame. Or make a second location: the shop in the morning."
    o = l3["own_prompt"]
    o.update(title="Rescue Your Weakest Shot, Then Write Its Prompt",
        task="Find the row your partner could not act out. Rewrite it as one filmable shot, then write its five-part prompt yourself.",
        frame="WEAK ROW: '…'\nTHE SHOT NOW: … seconds, who, one action, last frame\n\nREFERENCES: Image 1 is …, Image 2 is …\nSHOT TYPE: …, vertical 9:16\nSUBJECT: … (the look words from the sheet)\nACTION: … (one verb)\nLIGHTING: … from …\nSTYLE: …\nAVOID: …",
        must=["Your own weak row, quoted", "One person and one action", "Which picture is which", "All five parts, in your own words"],
        capture="Your old row beside the new prompt: outputs/my-capture-lab3.png.",
        upload=f"Replace the row and the prompt in {LD}, so that both are in your pack. Save the prompt as outputs/my-prompt-lab3.txt.")
    # ------------------------------------------------------------------ Lab 4: Production
    l4["skills"] = [k for k in l4["skills"] if "reference" not in k]
    l4.update(title="Film the Shots: One Prompt, One Clip, One Change", short="Film the shots", shot="Practical Exam Task 2", hook="The first result is never the shot. The third one usually is.",
        goal="Turn the Pre-Production Pack into clips: attach the character set and the location set, film each shot from its prompt and log every change.",
        scenario=T["lab4_scenario"])
    i = next(i for i, p in enumerate(l4["prereq"]) if p.startswith("Sign in")); l4["prereq"][i] = T["lab4_signin"]
    l3["tools"] = T["lab3_tools"]; l3["tools_short"] = T["tools_short"][3]
    l4["prereq"][0] = "Lab 3 done: your prompts, MeiLinSheet, TinSheet and ShopNight (or use data/reference-shot-list.csv and the trainer's sheets in labs/trainer-reference/)."
    k = next(i for i, p in enumerate(l4["prereq"]) if p.startswith("Time plan"))
    l4["prereq"][k] = f"Time plan for 35 minutes: pack out of {LD} 2, Shot 1 with one change 9, one character shot 6, your own prompt and its two clips 10, voice 4, clips into {LD} 4. Start the next clip while you judge the last one. Out of clips? Use the trainer's test clips in labs/trainer-reference/."
    l4["steps"][0] = dict(title=f"Take the pack out of {LD}", **T["lab4_start"])
    l4["deliverables"] = ["outputs/assets/: 3 or more video shots and 2 or more voice lines, each saved under its shot name",
                          "outputs/prompt-log.csv: every prompt, its result and what you changed, with the disclosure row filled in",
                          "Practical Exam Task 2: a screenshot of your own prompt and Prompt Log beside the clip it made, and the clip itself (MP4)"]
    l4["flow"][0] = ("folder", "Open the pack", f"Prompts, character set and location set, out of {LD} together.", "you")
    l4["flow"][1] = ("image", "Attach the sets", "The people, the place and the prop go in before the words.", "you")
    l4["check"] = l4["check"].replace("Practical Exam Task 3", "Practical Exam Task 2")
    l4["own_prompt"]["pp"] = "Practical Exam Task 2"
    l4["own_prompt"]["task"] = "Pick a 'generate' shot nobody has written for you (Shot 2 or Shot 4). Write the whole prompt yourself, attach its pictures, make the clip, change one part, make it again."
    l4["own_prompt"]["capture"] = l4["own_prompt"]["capture"].replace("Task 3", "Task 2")
    # ------------------------------------------------------------------ Lab 5: Post-Production, the quality check
    l5["shot"] = "Practical Exam Task 3"; l5["short"] = "Edit and quality check"
    l5["deliverables"][-1] = l5["deliverables"][-1].replace("Practical Exam Task 4", "Practical Exam Task 3")
    l5["goal"] = "Stitch, tighten, match, mix and caption Episode 1, pass the quality check and export it as a 60-second vertical episode."
    s = l5["steps"]; k = _at(l5, "Check the captions")
    cap = s[k]
    s[k:k + 1] = [dict(title="Check the captions and add the end card", where=LV,
            body=cap["body"].split(" Press Export,")[0],
            expect="Captions that a stranger can read on a phone with the sound off, and an end card that says when Episode 2 arrives."),
        dict(title="Run the quality check, fix it, then export", where=LV,
            body="Open Check in LahLah Video and clear every red line: gaps, shots over 10 seconds, captions outside the safe area, loudness. Then watch the episode four times: eyes only, ears only, on a phone, and once more from the exported file. "
                 "Press Export, choose Download MP4, 1080p and 30 frames per second, name it kueh-heiress-ep1.mp4 and copy it into outputs/.",
            expect=cap["expect"])]
    assert " Press Export," in cap["body"]
    l5["flow"][4] = ("check", "Check and export", "Captions, end card, quality check, then 1080x1920.", "you")
    l5["verify"].append("The Check tab shows no red line, and you have watched the exported file on a phone.")
    l5["check"] = "edit_check.py prints RESULT: EDIT OK and the Check tab in LahLah Video is clear. Take the Practical Exam Task 3 screenshot now: your timeline with the episode in the preview. Keep the exported MP4."
    o = l5["own_prompt"]; o["pp"] = "Practical Exam Task 3"; o["capture"] = o["capture"].replace("Task 4", "Task 3")
    # ------------------------------------------------------------------ Lab 6: finish the series
    i = _at(l6, "Rehearse the upload")
    l6["steps"].insert(i, dict(title="Give the episode a cover and end credits", where=LV,
        body=f"In {LV} open Text, then Cover. Stop on the loudest frame, press Use this frame, type the series name and 'EP 1', then Put it at the start. Keep both lines clear of the top 10% and the bottom 20%. Open Credits: your name and role, the line 'Made with AI', and 'Next: EP 2, tomorrow 8 pm'. Set five seconds and press Add end credits. "
             "Working with a neighbour? Open Video, then Episodes, press Add episodes, choose both files and press Play in order.",
        expect="A cover you can recognise at the size of a stamp, and an episode that ends on the next one, not on a black screen."))
    l6["steps"][i + 1]["title"] = "Rehearse the upload, and stop before Post"
    for L in (l5, l6):
        for st in L["steps"]: st.pop("shot", None)
    for L in LABS:
        blob = repr(L); assert "Task 4" not in blob, (L["num"], blob[blob.index("Task 4") - 80:blob.index("Task 4") + 20])
    assert sum(len(L["steps"]) for L in LABS) == n_steps + 3   # +2 in Lab 3, -1 storyboard table, +1 in Lab 5, +1 in Lab 6
    ui_v4.labs(LABS)
