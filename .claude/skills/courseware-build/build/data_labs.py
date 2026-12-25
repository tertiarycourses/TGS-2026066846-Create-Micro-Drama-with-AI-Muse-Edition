"""Single source for the six labs of "Create Micro Drama with AI".
Drives labs/lab-NN-*/ (Instructions PDF, data/, scripts/, outputs/), prompts/index.html, the deck's lab
slides and the Learner Guide. One story runs through all six: The Kueh Heiress, for Ondeh Days (fictional).

Step keys: title, body, prompt (copy-ready), where (tool to paste into), expect, cmd (optional terminal
check), shot (True = the screenshot the Practical Exam asks for).
flow rows: (icon, title, description, who)  who = "ai" or "you".
"""
AI = "Muse (muse.ai, the Muse app or WhatsApp)"
MU = "Muse (muse.ai)"
CC = "CapCut desktop"

LABS = [
# ============================================================================================ LAB 1
dict(num=1, goal="Time the hook, turn and cliffhanger of one real episode, and set the format rules for your own series.", code="01", slug="lab-01-format-teardown", skills=[], label="Lab 1", topic=1, day=1, minutes=30, lo="LO1", icon="phone",
 title="Format Teardown: Why You Kept Watching", short="Format teardown",
 hook="Before you write a word, take one episode apart and find the second it hooked you.",
 scenario="Ondeh Days, a heritage kueh shop in Joo Chiat, has hired you as showrunner of its first micro drama, The Kueh Heiress. "
          "Your first job is not writing. Watch one real micro drama episode, time its hook, turn and cliffhanger, then set the format "
          "rules your own series will follow: episode length, episode count, release cadence, safe zones and captions.",
 tools="A phone or browser for one free episode · a spreadsheet · " + AI,
 human="You judge where attention was won or lost. The assistant only tidies your notes.",
 paradigm="Watch, time, decide",
 deliverables=["outputs/episode-teardown.csv: one episode timed beat by beat",
               "outputs/format-sheet.csv: the format rules for The Kueh Heiress",
               "One sentence: the convention you will keep and the one you will break"],
 prereq=["Open data/series-brief.txt and read the Ondeh Days brief (2 minutes).",
         "Pick ONE free micro drama episode of 1 to 3 minutes: the first episode of any series on ReelShort or DramaBox, or a vertical drama episode on YouTube Shorts or TikTok.",
         "Have a stopwatch or the player's time bar visible."],
 flow=[("eye", "Watch once", "Play the episode without pausing. Note the second you decided to stay.", "you"),
       ("clock", "Time the beats", "Watch again. Log the hook, the turn and the cliffhanger with timestamps.", "you"),
       ("chat", "Tidy the log", "Paste your rough notes; the assistant returns a clean teardown table.", "ai"),
       ("list", "Set the format", "Fill in the Format Sheet for The Kueh Heiress.", "you"),
       ("check", "Check it", "Run the checker or the check prompt; fix any FAIL.", "ai")],
 steps=[
  dict(title="Watch one episode and time it",
       body="Play your chosen episode once straight through, then again with pauses. In data/episode-teardown-template.csv, log each beat: "
            "the time it starts, what you see, what you hear, and why you kept watching (or wanted to swipe). Save it as outputs/episode-teardown.csv.",
       expect="6 to 10 rows. The first row starts at 0 seconds and the last row is the cliffhanger."),
  dict(title="Turn rough notes into a clean teardown",
       where=AI,
       prompt="You are my script editor. Below are my rough notes on one micro drama episode.\n"
              "Return ONE table with these columns: start_sec, end_sec, beat (hook, setup, turn, escalation or cliffhanger), what_we_see, what_we_hear, why_i_stayed.\n"
              "Rules: keep my timings exactly; use only what is in my notes; do not invent plot; mark exactly one hook, one turn and one cliffhanger.\n"
              "Then, under the table, answer in one line each:\n"
              "1. In which second was attention won?\n"
              "2. Where would a bored viewer swipe away, and why?\n"
              "3. What question does the cliffhanger leave open?\n\n"
              "MY NOTES:\n[paste your notes here]",
       expect="A table with exactly one hook, one turn and one cliffhanger, and three one-line answers you agree with. Correct anything the assistant got wrong."),
  dict(title="Set the format rules for The Kueh Heiress",
       body="Open data/format-sheet-template.csv. Fill in every row for YOUR series: episode length in seconds, number of episodes, release cadence, "
            "aspect ratio, resolution, hook deadline, caption style, safe zones and where the series will be published. Save it as outputs/format-sheet.csv.",
       expect="Every row has a value. Episode length sits between 45 and 180 seconds and the hook deadline is 3 seconds or less."),
  dict(title="Check the Format Sheet",
       where=AI,
       cmd="python3 scripts/format_check.py outputs/format-sheet.csv",
       prompt="Check my micro drama Format Sheet against these rules and reply PASS or FAIL for each, with the fix in under 12 words:\n"
              "1. aspect_ratio is 9:16.\n2. resolution is 1080x1920.\n3. episode_length_sec is between 45 and 180.\n"
              "4. episode_count is between 5 and 100.\n5. hook_deadline_sec is 3 or less.\n6. captions are burned in and sit inside the safe zone.\n"
              "7. release_cadence names a day pattern and a time.\n8. every row has a value.\n\n"
              "MY FORMAT SHEET:\n[paste the sheet here]",
       expect="RESULT: FORMAT OK from the script, or eight PASS lines from the assistant."),
 ],
 verify=["The teardown names the exact second of the hook, the turn and the cliffhanger.",
         "The Format Sheet has a value in every row and passes all eight checks.",
         "You can say in one sentence which convention you keep and which you break."],
 check="Format Sheet passes all eight checks, and you can point to the second the episode hooked you.",
 trouble=[("The episode is behind a paywall after episode 1", "Episode 1 is enough. Tear down only the free episode."),
          ("The assistant invents plot you did not write", "Reply: 'Use only my notes. Remove anything I did not write.'"),
          ("You cannot find a turn", "Look for the moment new information changes what the character wants. If there is none, write 'no turn' and say what that cost the episode."),
          ("python3 is not installed", "Skip the script. Paste the check prompt into your AI assistant instead; it applies the same eight rules.")],
 challenge="Tear down a second episode from a different series and compare the hook times. Which one won you faster, and what did it show in its first frame?",
),
# ============================================================================================ LAB 2
dict(num=2, goal="Build a series bible: a logline, three characters and a six-episode arc in which every episode ends on an open question.", code="02", slug="lab-02-series-bible", skills=["micro_drama_story", "micro_drama_showrunner"], label="Lab 2", topic=2, day=1, minutes=35, lo="LO2", icon="book",
 title="Series Bible: Six Episodes That Pull You to the Next", short="Series bible", shot="Practical Exam Task 1",
 hook="A pretty clip gets one view. A premise with a question gets six.",
 scenario="Ondeh Days wants six episodes that make viewers care about a kueh shop. You will conceptualise the premise, design three characters "
          "who each want something, and construct a six-episode arc in which every episode ends on a reason to watch the next.",
 tools=AI + " as a writers' room (it can load the micro_drama_story skill) · a spreadsheet",
 human="You choose the premise and every cliffhanger. The assistant pitches options and stress-tests yours.",
 paradigm="Pitch, choose, stress-test",
 deliverables=["outputs/series-bible.csv: logline, three character rows and six arc rows",
               "A 25-word logline you can say aloud",
               "Practical Exam Task 1 screenshot: your series bible: logline, three characters (want, obstacle, flaw) and six-episode arc (hook, turn, cliffhanger, stakes)"],
 prereq=["Lab 1 done: outputs/format-sheet.csv exists (or use data/reference-format-sheet.csv).",
         "Read data/series-brief.txt again: the shop, the product, the brand rules."],
 flow=[("chat", "Pitch premises", "The assistant pitches five premises from the brief.", "ai"),
       ("target", "Choose one", "You pick and rewrite the logline in your own words.", "you"),
       ("users", "Design characters", "Want, obstacle and flaw for three characters.", "you"),
       ("route", "Build the arc", "Six rows: hook, turn, cliffhanger, stakes.", "ai"),
       ("check", "Stress-test", "Run the arc check; rewrite any weak cliffhanger yourself.", "you")],
 steps=[
  dict(title="Get five premises, choose one",
       where=AI,
       prompt="You are the head writer of a vertical micro drama studio. Read the brief, then pitch FIVE premises for a six-episode series.\n"
              "For each premise give: a title of 4 words or fewer; a logline of 25 words or fewer in the form "
              "'When [event], a [flawed character] must [goal] before [deadline], or [what is lost]'; and the one question that keeps a viewer watching to episode 6.\n"
              "Rules: the kueh shop is the setting, not the hero; no health or halal claims; no real people or real brands; "
              "each premise must work with three speaking characters and two locations.\n\n"
              "BRIEF:\n[paste data/series-brief.txt here]",
       expect="Five premises, each with a title, a logline and one series question. Pick one and rewrite the logline in your own words."),
  dict(title="Design three characters in three lines each",
       where=AI,
       prompt="For the premise I chose, draft a character sheet for THREE characters: the lead, the opponent and one ally whose loyalty is unclear.\n"
              "Return a table with these columns: name, age, role, want (what they chase on screen), obstacle (what blocks them), flaw (what they must overcome), "
              "look (hair, clothes and ONE signature detail nobody else in the story has, so the character can be recognised in one second), first_line (their first spoken line, 10 words or fewer).\n"
              "Under the table, write a VOICE CARD for each character in one line: age, pace, pitch and attitude (for example 'quick, flat, clipped, never raises her voice'). "
              "The voice should tell a viewer who is good and who is not.\n"
              "Rules: fictional Singapore names; the lead's flaw must cause at least one setback; the opponent must believe they are right.\n\n"
              "MY PREMISE:\n[paste your logline here]",
       expect="Three rows. Each character wants something a camera can show. Change anything that sounds generic; the 'look' column feeds Lab 3."),
  dict(title="Construct the six-episode arc",
       where=AI,
       prompt="Build the series arc as a table with exactly six rows, one per episode, and these columns: "
              "episode, title, hook (what we see in the first 3 seconds), turn (the new information that changes what the lead wants), "
              "cliffhanger (the last image or line, ending on an open question), stakes (1 to 5, never lower than the episode before), open_question.\n"
              "Rules: build every episode on four moves: HOOK (open on the loudest moment), BUILD-UP (an emotional swing every 20 to 30 seconds), ESCALATION (something unexpected raises the cost) and CLIFFHANGER (stop one moment too early, on a face); "
              "each episode's hook picks up the previous episode's cliffhanger; each episode is 60 to 75 seconds with two locations at most; episode 6 answers the series question and may plant one new question; "
              "no cliffhanger repeats an earlier one; no cliffhanger is a dream or a fake-out; the lead's flaw causes the setback in episode 3 or 4 and is overcome in episode 6.\n\n"
              "LOGLINE:\n[paste]\n\nCHARACTERS:\n[paste your character table]",
       expect="Six rows with stakes that never fall. Copy the logline, characters and arc into data/series-bible-template.csv and save it as outputs/series-bible.csv."),
  dict(title="Stress-test the arc and fix the weakest cliffhanger",
       where=AI,
       cmd="python3 scripts/arc_check.py outputs/series-bible.csv",
       prompt="Act as a sceptical viewer who swipes away easily. For each of my six episodes answer in one line: "
              "would you watch the next one, yes or no, and why. Then name the ONE weakest cliffhanger and say what is wrong with it "
              "(answered too soon, no open question, fake-out, or repeats an earlier one). Do not rewrite it for me.\n\n"
              "MY ARC:\n[paste your six rows]",
       expect="RESULT: ARC OK from the script. Then rewrite the weakest cliffhanger yourself, in your own words.",
       shot=True),
  dict(title="Check Episode 1 against the five story rules",
       where=AI + " (the micro_drama_story skill runs this check if installed)",
       prompt="Check Episode 1 of my series against these five story rules. Return a table: rule, PASS or FAIL, the moment in my episode that proves it, and a fix of 15 words or fewer for any FAIL.\n"
              "1. Question first: it opens on a moment that makes people ask why, and holds back the answer.\n"
              "2. Make us care: early on, the lead does something fair and is treated badly for it.\n"
              "3. The viewer knows more: we see a danger the lead cannot see.\n"
              "4. Every beat turns: each beat links to the last with 'but' or 'therefore', never 'and then'.\n"
              "5. Payoff, then reopen: a small win, then a bigger question, then stop.\n"
              "Do not rewrite my episode. Only judge it.\n\n"
              "EPISODE 1 ROW AND CHARACTERS:\n[paste]",
       expect="Five rows. Fix any FAIL yourself in the Episode 1 row; tomorrow's script is written from it. Save the voice cards in outputs/voice-cards.txt for Lab 4."),
 ],
 verify=["The logline names a flawed lead, a goal, a deadline and what is lost.",
         "Each character has a want, an obstacle and a flaw a camera can show.",
         "All six rows have a hook, a turn and a cliffhanger; stakes never fall; episode 6 pays off the series question.",
         "You rewrote at least one cliffhanger yourself."],
 check="arc_check.py prints RESULT: ARC OK. Take the Practical Exam Task 1 screenshot now: the logline, three characters (want, obstacle, flaw) and the six-episode arc (hook, turn, cliffhanger, stakes).",
 trouble=[("Every premise is about saving the shop", "Ask: 'Give me five more where the lead wants something personal and the shop is in the way.'"),
          ("Cliffhangers all end with someone arriving", "Tell the assistant which three types you have used and ask for a different type: a revelation, a choice or a reversal."),
          ("Stakes rise too fast", "Episode 2 at stakes 5 leaves nowhere to go. Start at 1 or 2 and rise one step at a time."),
          ("arc_check.py reports a fake-out", "A dream, a prank or 'it was nothing' cheats the viewer. Replace it with new information that is true.")],
 challenge="Write the one-paragraph pitch you would send the Ondeh Days owner: premise, why six episodes, and where the product appears without becoming an advertisement.",
),
# ============================================================================================ LAB 3
dict(num=3, goal="Write Episode 1 as a timed beat sheet, a script of 90 words or fewer and a vertical shot list with a coverage decision for every shot.", code="03", slug="lab-03-script-and-shot-list", skills=["micro_drama_story", "muse_storyboard"], label="Lab 3", topic=3, day=1, minutes=35, lo="LO3", icon="pen",
 title="Episode 1: Script and Shot List the Tools Can Shoot", short="Script and shot list", shot="Practical Exam Task 2",
 hook="Sixty seconds, six to eight shots, one question left open.",
 scenario="Episode 1 of The Kueh Heiress must hook in 3 seconds, turn by the half-way mark and cut on a cliffhanger. You will develop the timed beat sheet, "
          "the dialogue and a vertical shot list, and mark every shot as generate, imply or build in the editor, so that tomorrow's generation goes right the first time.",
 tools=AI + " (it can load the micro_drama_story and muse_storyboard skills) · a spreadsheet",
 human="You cut the lines and decide what is generated and what is implied. The assistant drafts and counts.",
 paradigm="Beat, script, shot",
 deliverables=["outputs/beat-sheet.csv: Episode 1 in timed beats",
               "outputs/script-ep1.txt: dialogue and voice-over, 90 words or fewer",
               "outputs/shot-list.csv: 6 to 8 vertical shots with coverage decisions",
               "outputs/storyboard.csv: the camera angle, move and frame for every shot",
               "Practical Exam Task 2 screenshot: your shot list"],
 prereq=["Lab 2 done: outputs/series-bible.csv exists (or use data/reference-series-bible.csv).",
         "Read data/tool-limits.txt: what AI video does well today and where it breaks."],
 flow=[("clock", "Beat sheet", "Time the hook, turn and cliffhanger for a 60-second episode.", "ai"),
       ("pen", "Script", "Dialogue and voice-over, then cut it by a third.", "you"),
       ("camera", "Shot list", "One row per shot: framing, subject, action, sound.", "ai"),
       ("hand", "Coverage", "Mark each shot generate, imply or editor.", "you"),
       ("check", "Check it", "Run the shot check; fix what the tools cannot shoot.", "you")],
 steps=[
  dict(title="Turn the Episode 1 arc row into a timed beat sheet",
       where=AI,
       prompt="Turn this Episode 1 arc row into a beat sheet for a 60-second vertical episode.\n"
              "Return a table: beat, start_sec, end_sec, what_happens, purpose. Use exactly these beats in order: hook (0 to 3), setup, turn, escalation, cliffhanger (last 5 to 8 seconds).\n"
              "Rules: the hook is an image, not an explanation; the turn begins between second 20 and second 30; "
              "the cliffhanger ends on an open question and is not answered; total length 55 to 65 seconds.\n\n"
              "EPISODE 1 ARC ROW:\n[paste the Episode 1 row from your series bible]\n\nCHARACTERS:\n[paste your character table]",
       expect="Five beats that add up to 55 to 65 seconds. Save the table as outputs/beat-sheet.csv."),
  dict(title="Write the dialogue, then cut a third of it",
       where=AI,
       prompt="Write the Episode 1 script from this beat sheet as a two-column table: time, line. Mark each line as DIALOGUE (who speaks) or VO (voice-over).\n"
              "Rules: 90 words in total at most; no line longer than 12 words; nobody says what the picture already shows; "
              "every line either moves the story or reveals character; the last line is cut off or leaves a question; Singapore English is welcome but keep it clear.\n"
              "After the table, list the three lines you would cut first and why.\n\n"
              "BEAT SHEET:\n[paste]",
       expect="A script of 90 words or fewer. Read it aloud against a stopwatch, cut what the picture can say, and save it as outputs/script-ep1.txt."),
  dict(title="Build the vertical shot list",
       where=AI,
       prompt="Turn the beat sheet and script into a shot list for 9:16 vertical video. Return a table with these columns: "
              "shot, start_sec, end_sec, framing (ECU, CU, MCU, MS or insert), subject, action (ONE action only), location, sound (dialogue, VO, SFX or music), coverage.\n"
              "Rules: 6 to 8 shots; no shot longer than 10 seconds; shot 1 is 3 seconds or less; one character per shot (a conversation is two singles, never a two-shot); "
              "faces in the upper two-thirds of the frame; move the camera closer as the stakes rise and make the LAST shot a CU or ECU on a face; any words the viewer must READ (a notice, a phone screen, a sign, the end card) have coverage = editor, never generate; "
              "for every other shot set coverage to generate, or imply if sound or a reaction can tell it instead.\n\n"
              "BEAT SHEET:\n[paste]\n\nSCRIPT:\n[paste]",
       expect="6 to 8 rows adding up to your episode length. Save the table as outputs/shot-list.csv."),
  dict(title="Check coverage against what the tools can do",
       where=AI,
       cmd="python3 scripts/shot_check.py outputs/shot-list.csv",
       prompt="Check my shot list against these rules. Reply PASS or FAIL per rule with the shot number and a fix of 15 words or fewer:\n"
              "1. 6 to 8 shots, total 55 to 65 seconds.\n2. Shot 1 is 3 seconds or less.\n3. No shot is longer than 10 seconds.\n"
              "4. Each shot has ONE action and ONE character.\n5. Readable text is coverage = editor.\n6. At least one shot is imply or editor.\n"
              "7. The last shot is the cliffhanger and does not answer the question.\n\n"
              "MY SHOT LIST:\n[paste]",
       expect="RESULT: SHOT LIST OK. Rewrite any failing shot yourself.",
       shot=True),
  dict(title="Storyboard the shots: angle, move and the close-up",
       where=AI + " (the muse_storyboard skill does this if installed)",
       prompt="Turn my shot list into a storyboard table with these columns: shot, camera_angle (eye level, low, high, top-down, over the shoulder, POV or insert), "
              "camera_move (push-in, pull-back reveal, whip pan, orbit, handheld or locked-off), frame_prompt (one sentence that describes the still frame, naming everyone in it and ending 'and nobody else'), "
              "line (the exact words spoken in that shot, or none), frame_file (leave empty).\n"
              "Rules: one camera move per shot; a low angle for whoever holds the power, a high angle for whoever is losing; the tension builds by cutting closer; "
              "the last shot holds on a face; keep my shot numbers and timings.\n\n"
              "MY SHOT LIST:\n[paste outputs/shot-list.csv]",
       expect="One row per shot. Save it as outputs/storyboard.csv. Pictures take seconds and video takes minutes: ask Muse to draw each row as a Muse Image frame (four per message, the sheets attached), or sketch the frames on paper."),
 ],
 verify=["The beat sheet has a hook in 3 seconds or less, a turn near the middle and a cliffhanger at the end.",
         "The script is 90 words or fewer and reads aloud inside the episode length.",
         "Every shot has one character, one action and a coverage decision.",
         "No readable text is left for the video model to generate."],
 check="shot_check.py prints RESULT: SHOT LIST OK. Take the Practical Exam Task 2 screenshot of your shot list now.",
 trouble=[("The script runs 80 seconds when read aloud", "Cut whole lines, not words. Start with any line that describes what we can see."),
          ("The assistant writes a two-shot argument", "Ask for two singles: 'Split the conversation into alternating close-ups, one character per shot.'"),
          ("A shot needs a readable sale notice", "Set coverage to editor: generate the hand holding a blank sheet, and type the words in LahLah Video."),
          ("Total length is over 65 seconds", "Merge two setup shots, or imply one with a sound effect over the next shot.")],
 challenge="Sketch a six-frame storyboard on paper: one 9:16 box per shot, stick figures allowed. Mark where the caption sits in each frame.",
),
# ============================================================================================ LAB 4
dict(num=4, goal="Generate the Episode 1 assets from five-part prompts, keep one character consistent across shots and log each refinement.", code="04", slug="lab-04-generate-assets", skills=["muse_reference_sheets", "muse_video", "muse_voice"], label="Lab 4", topic=4, day=2, minutes=35, lo="LO4", icon="wand",
 title="Generate the Assets: One Face, Every Shot, Three Voices", short="Generate the assets", shot="Practical Exam Task 3",
 hook="The first result is never the shot. The third prompt usually is.",
 scenario="Your shot list is locked. Now create the prompts that generate Episode 1: a character sheet that keeps Mei Lin's face the same in every shot, "
          "a backplate of the shop, the video shots and the voice lines. You log every prompt and what you changed, until each asset matches the script.",
 tools=MU + ": Muse Image for the sheets, Muse Video for the shots, Muse voices for the lines (the muse_reference_sheets, muse_video and muse_voice skills do the same steps) · a spreadsheet for the Prompt Log",
 human="You judge each result against the shot list and decide what to change. One change per attempt.",
 paradigm="Prompt, judge, refine",
 deliverables=["outputs/assets/: one character sheet, one prop sheet, one backplate, 3 or more video shots, 2 or more voice lines",
               "outputs/prompt-log.csv: every prompt, its result and what you changed",
               "The disclosure row filled in for the episode",
               "Practical Exam Task 3 screenshot: your Prompt Log beside one generated shot"],
 prereq=["Lab 3 done: outputs/shot-list.csv exists (or use data/reference-shot-list.csv).",
         "Sign in to Muse (muse.ai, the Muse app or WhatsApp; 18 and over, check the sign-up screen). Start a side chat called Kueh Heiress and do every step of this lab in it, so Muse can reuse your sheets. The free plan has a weekly usage limit: this lab uses about 4 pictures, 3 to 6 clips and 3 voice lines.",
         "Read data/disclosure-checklist.txt (1 minute).",
         "Optional: attach each zip from this folder's skills/ subfolder in Muse and type: Install this as a custom skill in ~/workspace/custom-skills/ and confirm it loads."],
 flow=[("user", "Character sheet", "Generate Mei Lin once; reuse that image in every shot.", "ai"),
       ("image", "Backplate", "Generate the empty shop at night as a still.", "ai"),
       ("video", "Video shots", "Image-to-video, 9:16, one action per shot.", "ai"),
       ("eyecheck", "Judge and refine", "Compare with the shot list; change one thing; log it.", "you"),
       ("chat", "Voice", "Generate the lines; keep one voice per character.", "ai")],
 steps=[
  dict(title="Generate the character sheet for your lead",
       where=MU + " · Muse Image, 16:9 (or the muse_reference_sheets skill)",
       prompt="Character reference sheet, landscape 16:9, three panels side by side on a plain mid-grey background. One fictional woman, 27, Singaporean Chinese, "
              "shoulder-length black hair tied in a low ponytail, pale blue office shirt with sleeves rolled to the elbow, dark trousers, flat black shoes, thin silver watch on the left wrist.\n"
              "Panel 1: full body from the FRONT, cropped at the neck, with NO head and no face visible.\n"
              "Panel 2: full body from the BACK, same outfit, the low ponytail visible.\n"
              "Panel 3: a close-up of her FACE, tired but determined, natural skin texture.\n"
              "Exactly one face on the whole sheet, in panel 3. Soft even studio light, photorealistic, 50mm lens look. No text, no logo, no watermark.",
       expect="One sheet, three panels, one face. Save it as outputs/assets/MeiLinSheet.png and attach it to every shot she is in. If a face appears in panel 1, generate again with 'NO head' repeated."),
  dict(title="Generate the prop sheet for the tin",
       where=MU + " · Muse Image, 16:9",
       prompt="Prop reference sheet, landscape 16:9, plain mid-grey background, six views of ONE dented vintage biscuit tin with faded floral print: "
              "1 closed, front; 2 closed, three-quarter; 3 lid off, seen from above, five blank cream recipe cards standing in a row with ONE obvious empty slot where a sixth card is missing; "
              "4 close-up of that single empty slot; 5 the tin's paper lining peeled back; 6 half a rectangular recipe card, torn cleanly, lying beside the tin. "
              "Same tin, same dents, same print in every view. Soft even light, photorealistic. No readable handwriting, no text, no logo.",
       expect="Six views of the same tin, with ONE clear empty slot. Save it as outputs/assets/TinSheet.png. If it shows up twice, it gets a sheet. (Course test: 'a row of cards with one gap' lost the gap; 'five cards and ONE obvious empty slot' kept it.)"),
  dict(title="Generate the shop backplate",
       where=MU + " · Muse Image, 9:16",
       prompt="Empty interior of a small heritage kueh shop in a Singapore shophouse at night, vertical 9:16, seen in a three-quarter view from the doorway so the counter, the floor and the back shelves all show. Glass display counter on the left with bamboo steamer baskets, "
              "green-and-white mosaic floor tiles, wooden shelves with glass jars, one warm tungsten bulb above the counter, blue streetlight through the shutter slats. "
              "No people. Static camera at chest height, shallow depth of field. Photorealistic, muted warm palette with teal shadows. No readable signs, no text.",
       expect="An empty room you could stand a character in. Save it as outputs/assets/ShopNight.png. People come from their own sheets; reuse this so the shop looks the same in every shot."),
  dict(title="Generate Shot 1, the hook",
       where=MU + " · Muse Video, vertical 9:16 (no aspect setting: the course test gave 720x1280 files; Muse picks 5 or 10 seconds)",
       prompt="SHOT TYPE: extreme close-up, static camera, vertical 9:16.\n"
              "SUBJECT: a woman's hands with a thin silver watch, opening a dented vintage biscuit tin on a glass counter.\n"
              "ACTION: the lid lifts; inside are handwritten recipe cards in a row, with one empty gap between them.\n"
              "LIGHTING: one warm tungsten bulb from above, deep teal shadows, dust in the light.\n"
              "STYLE: photorealistic drama, shallow depth of field, 35mm film grain, slow and tense.\n"
              "AUDIO: metal lid scrape, quiet room tone, no music, no speech.\n"
              "AVOID: readable handwriting, extra fingers, camera shake, text on screen.",
       expect="A 5 or 10-second clip you will trim to 3 seconds. Log the prompt as version 1 in outputs/prompt-log.csv with what matched and what did not. In the course test, version 1 drew a different tin and older hands: nothing was attached."),
  dict(title="Refine: change ONE thing and log it",
       where=MU + " · Muse Video",
       prompt="[Paste your Shot 1 prompt again with ONE change. Examples that worked in the course test:]\n"
              "Attach TinSheet from this chat as Image 1, and add the line: REFERENCES: Image 1 is the dented floral tin.\n"
              "or\n"
              "SUBJECT: the hands of a 27-year-old woman, short unpainted nails, thin silver watch on the left wrist, opening the tin.\n"
              "or\n"
              "ACTION: the lid lifts; blank cream cards stand in a row with one empty slot.\n\n"
              "[Describe a reference by what it shows, never by its name: when the prompt said 'Image 1 = TinSheet v2', Muse Video printed the word TinSheet on the tin. "
              "Add to AVOID: no lettering or labels on any object.]",
       body="Compare the result with your shot list row: framing, subject, action, light, length. Write the mismatch in the log, change ONE line of the prompt, generate again. "
            "Stop when the shot matches the script or after three versions; then decide to accept, re-plan the shot, or build it in the editor.",
       expect="Two or three logged versions of Shot 1, each with one change and its effect. The accepted version is marked 'yes' in the log.",
       shot=True),
  dict(title="Generate the character shots with the reference image",
       where=MU + " · Muse Video (first line: attach MeiLinSheet, ShopNight and TinSheet from this chat as Images 1, 2 and 3)",
       prompt="Attach MeiLinSheet, ShopNight and TinSheet from this chat as Images 1, 2 and 3, then generate this clip:\n"
              "REFERENCES: Image 1 is the woman, Image 2 is the empty shop, Image 3 is the tin.\n"
              "SHOT TYPE: close-up, slow push-in, vertical 9:16, face in the upper third of the frame.\n"
              "SUBJECT: the same woman as Image 1: low ponytail, pale blue office shirt with rolled sleeves, thin silver watch on the left wrist.\n"
              "ACTION: she looks down at the tin from Image 3, then up towards the door, breathing out once.\n"
              "LIGHTING: warm tungsten key from above right, teal fill from the street, the shop from Image 2.\n"
              "STYLE: photorealistic drama, shallow depth of field, 35mm film grain, the same film look as every shot.\n"
              "CAST: Mei Lin, and nobody else.\n"
              "AUDIO: quiet room tone, a distant motorbike, no music, no speech.\n"
              "AVOID: a second person, a change of outfit or hairstyle, lettering or labels on any object, text on screen, looking into the lens.",
       expect="The same face, hair, shirt and watch as the character sheet: in the course test these three pictures kept all four and the tin. Her line comes from the next step, not from the clip. Generate your remaining 'generate' shots the same way, one action each, and log them. With the muse_video skill installed, Muse writes these prompts from your shot list and waits for your yes before making any clip."),
  dict(title="Generate the voice lines",
       where=MU + " · Muse voices (text to speech; or the muse_voice skill)",
       prompt="Make these voice lines with your text-to-speech, one MP3 per line, word for word, a different voice for each character. Tell me the voice ID and speed you used for each.\n"
              "Mei Lin (27, quick, flat, holding back tears): \"I can fix this.\"\n"
              "Ah Ma, voice note (elderly woman, warm, slightly breathless, slow): \"Mei Mei, if you are hearing this, the tin is yours now. One thing. Don't trust Vivian...\"\n"
              "Darren (30, polite, uncomfortable, quick): \"Thirty days, Mei Lin. After that, the shop is sold.\"",
       expect="Three MP3s, saved in outputs/assets/. Write each voice ID and speed in your show notes and reuse them every episode (course test: Paloma 115, Myrtle 80, Twenty 110). No voice in the catalogue has a Singapore accent: pace and pauses carry the character. Fill in the disclosure row of the Prompt Log."),
 ],
 verify=["Mei Lin has the same face, hair, shirt and watch in every shot she appears in.",
         "Every 'generate' shot in the shot list has at least one logged prompt with the five parts: shot type, subject, action, lighting, style.",
         "At least one shot shows two or more versions with ONE change between them and a note on the effect.",
         "No generated asset contains readable text, a real person's likeness or a real brand.",
         "The disclosure row says which assets are AI-generated and which label you will switch on."],
 check="prompt_log_check.py prints RESULT: PROMPT LOG OK. Take the Practical Exam Task 3 screenshot now: your Prompt Log beside one generated shot.",
 check_cmd="python3 scripts/prompt_log_check.py outputs/prompt-log.csv",
 trouble=[("Her face changes between shots", "Attach the sheet to every shot and repeat the same four look words. The sheet must show only ONE face."),
          ("The clip shows garbled writing", "Do not ask for writing. Add 'no readable text' and build the words in LahLah Video."),
          ("Two actions blur into one", "One action per shot. Split 'opens the tin and gasps' into two shots."),
          ("A generation is queued for minutes", "Queue the next shot while you wait, and write the log entry for the last one."),
          ("Muse says you have reached your usage limit", "Tell your trainer. Use the trainer's test assets (labs/trainer-reference/muse-test/) and data/reference-assets-list.txt, and continue the Prompt Log with your prompts and judgements."),
          ("A word appears on a prop", "You named a reference inside the prompt. Describe it by what it shows ('Image 1 is the tin') and add 'no lettering or labels on any object' to AVOID.")],
 challenge="Generate the same shot in a second style (for example, anime or soft watercolour). Which style hides AI flaws better, and which fits Ondeh Days?",
),
# ============================================================================================ LAB 5
dict(num=5, goal="Assemble, tighten, match, mix, caption and export Episode 1 as a 60-second vertical episode.", code="05", slug="lab-05-edit-episode-1", skills=["micro_drama_edit"], label="Lab 5", topic=5, day=2, minutes=35, lo="LO5", icon="film",
 title="Edit Episode 1: Cut for the Thumb", short="Edit Episode 1", shot="Practical Exam Task 3",
 hook="Separate clips become one episode when the cuts, the sound and the look agree.",
 scenario="You have the clips, the stills and the voices. Assemble them into a vertical episode that holds a viewer to the last frame: "
          "cut to the beat sheet, hide the joins between separately generated shots, mix dialogue over music, add captions inside the safe zone and export.",
 tools=CC + " (9:16 project), or LahLah Video, or Muse with the micro_drama_edit skill (ffmpeg on Muse's own computer) · headphones",
 human="You choose every cut point. Auto captions and auto beat tools propose; you correct.",
 paradigm="Assemble, tighten, finish",
 deliverables=["outputs/kueh-heiress-ep1.mp4: 9:16, 1080x1920, 55 to 65 seconds",
               "outputs/edit-decision-list.csv: every cut, with its reason",
               "Practical Exam Task 3 screenshot: your CapCut timeline with the episode in the preview"],
 prereq=["Lab 4 done: clips, stills and voice files in outputs/assets/ (or the trainer's shared asset pack).",
         "CapCut desktop installed and opened; headphones connected.",
         "Open data/safe-zones.txt and outputs/beat-sheet.csv side by side."],
 flow=[("layers", "Assemble", "New 9:16 project; drop shots in shot-list order.", "you"),
       ("clock", "Tighten", "Trim every shot to its beat; hook in 3 seconds.", "you"),
       ("eyecheck", "Continuity", "Fix jumps in light, eyeline and position.", "you"),
       ("megaphone", "Sound", "Dialogue first, then room tone, effects and music.", "you"),
       ("chat", "Caption and export", "Auto captions, corrected by you; export 1080x1920.", "ai")],
 steps=[
  dict(title="Choose your route, then assemble the rough cut",
       body="Three routes lead to the same episode. CapCut by hand is the default. LahLah Video: ask Muse (micro_drama_edit skill) for lahlah-edit.json, then File → Open edit… and every shot lands in order. "
            "All in Muse: give Muse your edit decision list and it cuts, dubs the voice files, captions and exports with ffmpeg on its own computer; download the result. Whichever you choose, finish on a timeline you can screenshot. "
            "In CapCut: New project → Ratio 9:16. Import everything in outputs/assets/. Drop the shots on the timeline in shot-list order, stills included "
            "(set each still to its planned length and add a slow scale from 100% to 108% so it is never frozen). Do not trim yet. Play it once.",
       expect="A timeline of 6 to 8 clips in story order, probably 15 to 25 seconds too long."),
  dict(title="Tighten to the beat sheet",
       body="Trim each clip to its planned length from the shot list. Cut on action: leave a movement half-finished in one shot and finish it in the next. "
            "The hook must be over by second 3 and the turn must land where your beat sheet says. In data/edit-decision-list-template.csv, log each cut: "
            "shot, in, out, length and the reason. Save it as outputs/edit-decision-list.csv.",
       expect="Total length 55 to 65 seconds. No shot runs past 10 seconds, and the average shot is under 8 seconds."),
  dict(title="Fix one continuity break",
       body="Play the joins. Find one place where two separately generated shots do not match (light, colour, eyeline, prop or position) and fix it with ONE of these: "
            "apply the same colour adjustment to both shots; flip a shot so the eyeline matches; crop to hide the mismatch; insert a cutaway of the tin between them; "
            "or cover the join with a sound effect that starts before the cut.",
       expect="The join you fixed no longer catches the eye. Note the fix in the edit decision list."),
  dict(title="Mix the sound: dialogue first",
       body="Place the voice files under their shots: each line starts where the lips move, and the clip's own sound is muted under it (Muse Video does not voice lines reliably). Add room tone under the whole episode so silence never drops to nothing. Add two or three sound effects on actions "
            "(lid, door, phone buzz). Add music last and keep it under the voices: dialogue peaks near -6 dB, music 12 to 18 dB below it. End the last line on the cut to black.",
       expect="With eyes closed you can follow the story. No line is drowned by music."),
  dict(title="Finish it like a series: freeze, flash and name cards",
       body="Add the three finishing touches that tell the viewer this is a serial. 1) Freeze the last frame on Mei Lin's face for 1 to 2 seconds and drain the colour to black and white. "
            "2) Put each character's name on screen the first time we meet them (two words, top of the lower third), never again. "
            "3) If your episode has a flashback, mark it with a white flash in and out and a soft, dreamy look between. Drop the music one beat before the voice note's last line.",
       where=AI + " (or the micro_drama_edit skill)",
       prompt="I am editing a 60-second vertical micro drama episode. From my edit decision list below, tell me exactly where to put: "
              "(1) the freeze-frame and black-and-white on the last shot, with its start time and length; (2) a name card for each character at their first appearance, with the time and the two words; "
              "(3) the beat where the music drops before the final line. Return a table: effect, start_sec, end_sec, clip, how to do it in CapCut. Do not add any other effects.\n\n"
              "MY EDIT DECISION LIST:\n[paste outputs/edit-decision-list.csv]",
       expect="A short table of three or four effects with times. Apply them, then play the last five seconds: time should stop on the question."),
  dict(title="Caption, title and export",
       where=CC + " → Text → Auto captions",
       body="Run Auto captions, then correct every name and every Singlish word by hand. Keep captions to two lines, large, high contrast, inside the safe zone "
            "(clear of the top 10% and the bottom 20% of the frame). Type the sale notice and the end card as text in CapCut: 'EP 2 · TOMORROW 8PM'. "
            "Export: 1080x1920, 30 fps, MP4 (H.264). Save as outputs/kueh-heiress-ep1.mp4.",
       expect="A 55 to 65 second vertical MP4 that plays with captions on a phone held upright.",
       shot=True),
 ],
 verify=["The hook is over by second 3 and the last frame is the cliffhanger.",
         "Total length is 55 to 65 seconds; no shot is longer than 10 seconds.",
         "Light and colour match across the joins; one continuity fix is logged.",
         "Dialogue is clear over the music; room tone runs throughout.",
         "Captions are correct, two lines at most and inside the safe zone.",
         "The file is 1080x1920 MP4 and plays on a phone."],
 check="edit_check.py prints RESULT: EDIT OK. Take the Practical Exam Task 3 screenshot now: your CapCut timeline with the episode in the preview.",
 check_cmd="python3 scripts/edit_check.py outputs/edit-decision-list.csv",
 trouble=[("The episode is 80 seconds long", "Cut the setup first. If a shot only repeats what the last one showed, remove it."),
          ("A still looks frozen", "Add a slow scale or a slow pan, and lay room tone under it."),
          ("Two shots have different colour", "Copy the adjustment from one clip and paste it on the other, then lower saturation on both."),
          ("Auto captions spell 'ondeh' wrongly", "Edit the caption text by hand. Names and Singlish always need a human."),
          ("CapCut is not installed", "Use LahLah Video (free, Mac and Windows) or CapCut on the web (capcut.com) with the same steps, or pair with a neighbour."),
          ("The freeze-frame looks like a glitch", "Hold it at least one full second, drain the colour and let the last line of audio finish over it.")],
 challenge="Make a second export that is 10 seconds shorter. Screen both to a neighbour without telling them which is which. Which one did they finish?",
),
# ============================================================================================ LAB 6
dict(num=6, goal="Write the publishing pack for Episode 1, read three retention curves and decide three changes for Episode 4.", code="06", slug="lab-06-publish-and-analyse", skills=["micro_drama_cover_trailer", "micro_drama_publish"], label="Lab 6", topic=6, day=2, minutes=30, lo="LO6", icon="chart",
 title="Publish and Analyse: Let the Curve Rewrite Episode 4", short="Publish and analyse",
 hook="A retention curve is not a grade. It is a note on your script, timed to the second.",
 scenario="Episodes 1 to 3 of The Kueh Heiress have been live for a week. Write the publishing pack for Episode 1, then read the analytics for all three episodes: "
          "find the second where viewers left, match it to the beat sheet, and determine one structural, one scripting and one editing change for Episode 4.",
 tools="A spreadsheet · " + AI + " (it can load the micro_drama_cover_trailer and micro_drama_publish skills)",
 human="You decide the three changes. The assistant only helps you read the table.",
 paradigm="Read, match, decide",
 deliverables=["outputs/publishing-pack.csv: title, caption, hashtags, cover frame, AI label, post time",
               "outputs/change-plan.csv: three findings, each with evidence, cause and a change for Episode 4",
               "outputs/cover-prompts.txt, outputs/trailer-script.csv and outputs/money-plan.csv: the covers, the trailer and the free-to-paid plan"],
 prereq=["Open data/analytics-ep1-3.csv, data/analytics-summary.csv and data/beat-sheets-ep1-3.csv.",
         "Read data/metric-definitions.txt (1 minute)."],
 flow=[("megaphone", "Publishing pack", "Title, caption, cover frame, AI label, post time.", "you"),
       ("chart", "Read the curve", "Find the steepest 6-second drops from second 4 onwards.", "ai"),
       ("search", "Match the beat", "Which beat was on screen at each drop?", "you"),
       ("lightbulb", "Name the cause", "Structure, script or edit?", "you"),
       ("flag", "Decide", "One change of each kind for Episode 4.", "you")],
 steps=[
  dict(title="Write the publishing pack for Episode 1",
       where=AI,
       prompt="Draft a publishing pack for Episode 1 of a vertical micro drama. Return a table with these rows: "
              "title (40 characters or fewer, states the hook, no spoilers), caption (first line 60 characters or fewer and ends on a question), hashtags (3 to 5), "
              "cover_frame (which second of the episode, and why that frame), ai_label (on or off, and why), post_time, pinned_comment (points to episode 2).\n"
              "Rules: no clickbait the episode does not deliver; no health or halal claims; the AI label is ON because the scenes are realistic and AI-generated.\n\n"
              "EPISODE 1 BEAT SHEET:\n[paste outputs/beat-sheet.csv]",
       expect="Seven rows. Edit them into your own words and save as outputs/publishing-pack.csv. With Instagram connected, Muse can turn the pack into a Reel and show it as an approval card. In class, read the card and do not approve it."),
  dict(title="Find the steepest drops after the opening",
       where=AI,
       cmd="python3 scripts/retention_report.py data/analytics-ep1-3.csv",
       prompt="Below are two tables for three episodes: per-second audience retention (percentage of viewers still watching), then views, likes, comments, shares and follows.\n"
              "For EACH episode report: the viewed versus swiped-away rate (retention at second 3), the completion rate (retention at the last second), "
              "the engagement rate ((likes + comments + shares) / views), and the two steepest drops from second 4 onwards, each measured over a 6-second window, as 'from second X to second Y, minus Z points'.\n"
              "Do not explain the causes. Only report the numbers in one table.\n\n"
              "DATA:\n[paste data/analytics-ep1-3.csv, then data/analytics-summary.csv]",
       expect="One table of numbers for three episodes. Check two of the figures against the CSV yourself."),
  dict(title="Match each drop to the beat on screen",
       body="Open data/beat-sheets-ep1-3.csv. For each drop, find the beat that was on screen in those seconds. Write what the viewer was looking at and hearing. "
            "Then name the cause as one of three kinds: STRUCTURE (the beat is in the wrong place or missing), SCRIPT (the line or scene does not earn its time) "
            "or EDIT (pace, sound, caption or a visible join).",
       expect="Three findings, each with a timestamp, a beat and a cause you can defend."),
  dict(title="Decide the changes for Episode 4",
       body="In data/change-plan-template.csv write three rows, one of each kind. Each row has: finding (the number), evidence (episode and seconds), cause, "
            "change for Episode 4 (specific enough for an editor to carry out), and how you will know it worked (which metric, and by how much). "
            "Save it as outputs/change-plan.csv.",
       cmd="python3 scripts/change_plan_check.py outputs/change-plan.csv",
       expect="RESULT: CHANGE PLAN OK. One structural, one scripting and one editing change, each tied to a number."),
  dict(title="Design the covers",
       where=AI + " (or the micro_drama_cover_trailer skill)",
       prompt="Write image prompts for the covers of my vertical micro drama, The Kueh Heiress. Return FOUR prompts:\n"
              "1. A portrait cover for a drama-app grid (about 3:4). 2. A 9:16 cover for Shorts, Reels and TikTok. 3. The 9:16 cover with ONLY the title. 4. The 9:16 cover with NO title (the trailer ends on it).\n"
              "Rules: show the loudest moment of Episode 1 (a face mid-reaction, the tin, the flame), not a group photo; the title 'THE KUEH HEIRESS' lettered large, high contrast, readable at thumbnail size; "
              "say which character sheets to attach; fictional people only, no real brands, no logos.\n\n"
              "EPISODE 1 BEAT SHEET:\n[paste outputs/beat-sheet.csv]",
       expect="Four prompts. Save them in outputs/cover-prompts.txt. Then ask Muse Image for the 9:16 cover with MeiLinSheet and TinSheet attached, and check every letter of the title: in the course test it spelled the title right but drew the wrong tin when TinSheet was not attached."),
  dict(title="Write the trailer script and the money plan",
       where=AI + " (or the micro_drama_cover_trailer and micro_drama_publish skills)",
       prompt="Write a one-minute trailer script for The Kueh Heiress as a table: line_no, narrator_line (10 short lines that tell the story up to the twist, never the ending), "
              "real_line (a line from the episode that plays after the narrator stops, or none), shot_under_it. End with a white flash into the no-title cover as a 5-second motion poster and the line 'Watch the series.'\n"
              "Then write a money plan table with rows TikTok, YouTube Shorts, a drama app and Ondeh Days, and columns free (which episodes), paid (which episodes or what), rule (the platform rule to check first).\n\n"
              "SERIES ARC:\n[paste the six rows of outputs/series-bible.csv]",
       expect="A trailer of about ten narrator lines and a four-row money plan. Save them as outputs/trailer-script.csv and outputs/money-plan.csv. Check each platform's current terms before you rely on a row."),
 ],
 verify=["The publishing pack has a title that states the hook, a cover frame choice and the AI label switched on.",
         "You can state the swipe-away rate, completion rate and engagement rate of each episode.",
         "Each finding names the episode, the seconds and the beat on screen.",
         "The Change Plan has one structural, one scripting and one editing change, each with a target metric."],
 check="change_plan_check.py prints RESULT: CHANGE PLAN OK, and each change is tied to a timestamp.",
 trouble=[("The assistant explains causes when asked for numbers", "Reply: 'Numbers only. I will decide the causes.'"),
          ("Completion looks high but views are low", "Then the problem is before second 3, or in the title and cover frame. Look at the swipe-away rate."),
          ("Every drop looks like 'boring'", "'Boring' is not a cause. Name what was on screen: a recap, a line that repeats the picture, a slow push with no new information."),
          ("Your change is 'make it more engaging'", "Rewrite it so an editor could do it: 'Move the sale notice from second 34 to second 22'.")],
 challenge="Episode 3 lost more viewers at the start than Episode 2. Rewrite the first 3 seconds of Episode 4 as one image and one line of 6 words or fewer.",
),
]

# Version 3 (24 Dec 2026): LahLah Drama and LahLah Video steps, and the own-prompt challenge in every lab
import labs_v3
labs_v3.extend(LABS)
import labs_v4
labs_v4.extend(LABS)

# Practical Exam evidence map: task -> lab (used by the deck, LG, FG and AP so they never drift)
PP_EVIDENCE = {1: 3, 2: 4, 3: 5}
for _L in LABS:
    assert all(len(f) == 4 for f in _L["flow"]), _L["num"]
assert sum(L["minutes"] for L in LABS if L["day"] == 1) == 100 and sum(L["minutes"] for L in LABS if L["day"] == 2) == 100   # CP: Drill and Practice 100 min a day
