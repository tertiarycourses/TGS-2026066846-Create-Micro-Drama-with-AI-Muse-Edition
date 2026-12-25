"""Version 4 layer, shared word for word by the three editions (25 Dec 2026): the course is three topics, Pre-Production,
Production and Post-Production. load(n) returns the content module of part n with the slides regrouped:
the prompt, character-sheet and location slides move from part 4 (Production) to part 3 (Pre-Production), because LahLah Drama
now finishes every prompt, the character set and the location set before anything is filmed. New slides are added, none is dropped.
Every builder calls load(n) instead of importing content_tN directly. Edition differences come from tool_v3.TOOL only."""
import importlib, ui_v4
from tool_v3 import TOOL as T
import course_data as C

APP = "LahLah Drama, a free course app by Tertiary Infotech Academy. The stories are samples; every person is fictional and drawn with AI. Screen captured 25 Dec 2026."
VID = "LahLah Video, the free course editor by Tertiary Infotech Academy. Screen captured 25 Dec 2026."
TOOLS = "Course tests: Higgsfield and ChatGPT (GPT-6.3 Astra, in Codex) 24 Dec 2026, Meta Muse (free plan, Singapore) 28 Nov 2026. Plans change: read the screen on the day."

# ---------------------------------------------------------------- what moves from Production to Pre-Production
MOVE_B = ["A Video Prompt Has Five Parts. Write All Five, Every Time.", "Same Shot, Two Prompts", "Good Practice for Prompts: Seven Habits",
          "One Face Across Every Shot: the Character Sheet Method", "The Character Sheet: Front Without the Head, Back, Face Close-Up",
          "Props and Places Get Sheets Too", "Images First: Sheets, Backplates and Stills"]
MOVE_DEMO = ["Your Shot List Is Already a Set of Prompts", "Prompt Demo: Rachel's First Shot, Written from Nothing"]

def _take(lst, title):
    i = next(k for k, sp in enumerate(lst) if sp["t"] == title); return lst.pop(i)
def _at(lst, title): return next(k for k, sp in enumerate(lst) if sp["t"] == title)
def _after(lst, title, *specs):
    i = _at(lst, title); lst[i + 1:i + 1] = list(specs)

# ================================================================ TOPIC 1, part 1C: the Pre-Production Pack
PACK = dict(k="cards", t="Six Things Leave Pre-Production. The Camera Waits for All Six.", s="Together they are your Pre-Production Pack. Somebody who has never met you could film from it.",
    items=[("Story and arc", "One logline, three characters, six episodes that each end on an open question.", "book"),
           ("Script", "Episode 1 in 90 words or fewer, timed against five beats.", "pen"),
           ("Shot list", "Six to eight vertical shots. Each has a length, one person and one action.", "list"),
           ("Character set", "One sheet for everybody who appears twice. The face never changes again.", "users"),
           ("Location set", "One empty picture of every place. The room never changes again.", "store"),
           ("A prompt for every shot", "Five parts, and the names of the pictures that go with it.", "wand")], cols=3,
    tip="Practical Exam Task 1 asks for this pack. You finish it in Lab 3.",
    x="Pre-production ends when six things exist: the story and its arc, the script, the shot list, the character set, the location set and one prompt for every shot. "
      "The character set holds one reference sheet for each person who appears more than once. The location set holds one empty picture of every place. "
      "The prompts tell the video tool what happens in each shot and which of those pictures to follow. Test the pack with one question: could somebody who has never met you film the episode from it? "
      "If a row is missing, finish it now. A missing decision costs one minute on Day 1 and a wasted clip on Day 2.")
MATCH = dict(k="table", t="Every Prompt Travels with Its Pictures", s="Episode 1 of The Kueh Heiress. The video tool sees only what you attach, so decide it here, shot by shot.",
    head=["Shot", "What happens", "From the character set", "From the location set", "Prop"],
    body=[("1 · 3 s", "The lid lifts: one gap", "Nobody: hands only, described in words", "Shop at night", "The tin"),
          ("2 · 8 s", "Mei Lin counts the cards", "Mei Lin", "Shop at night", "The tin"),
          ("4 · 7 s", "Darren steps in with a paper", "Darren", "Shop doorway", "Blank paper"),
          ("6 · 10 s", "She looks from the paper to the tin", "Mei Lin", "Shop at night", "The tin"),
          ("3, 5, 7", "A photo, a notice, a voice note", "Nobody", "The shop, for a still", "Type the words")],
    colw=[1.2, 3.4, 3.0, 2.5, 2.0],
    tip="A person with no sheet becomes a stranger. In the course test, Darren had no sheet and came back as a different man.",
    src="Trainer's Episode 1 shot list (labs/trainer-reference/shot-list.csv) and course tests, 28 Nov and 24 Dec 2026.",
    x="Go down the shot list and write, for every shot, which picture from the character set it needs, which picture from the location set and which prop. "
      "Shot 6 needs three pictures: Mei Lin, the shop at night and the tin. Shot 1 shows only hands, so it needs the tin and the shop. Shots 3, 5 and 7 are built in the editor: LahLah Drama writes a prompt for one still picture, and you type the words over it. "
      "In the course test one shot was filmed without a sheet for Darren. His clothes followed the words, but he was a different man. The pictures carry what words cannot.")
CLEAR = dict(k="shot", path="dr-prompt-one-shot.png", t="One Card per Shot: the Prompt, the People, the Place", s="Open Prompts in LahLah Drama. If you can film from the card without asking a question, it is ready.",
    steps=[("Read the prompt aloud", "The five parts, plus the sound and what to avoid."),
           ("Look at Image 1", "The person, from your character set. The prompt says so by name."),
           ("Look at Image 2", "The empty place, from your location set. A missing one is marked."),
           ("Copy prompt, attach in order", "Image 1 first, then Image 2, then paste into " + T["name"] + ".")],
    label="LahLah Drama · Prompts, one shot", src=APP,
    x="Demonstration. In LahLah Drama open Prompts and choose one shot of The Last Cup. The card shows the whole prompt: a first line with the length and the shape, a REFERENCES line, the five parts you know, then AUDIO and AVOID. Beside it are the pictures the shot needs, already numbered: Image 1 is the person from the character set, Image 2 is the place from the location set. "
      "The prompt says which attached picture is which person and which is the room. If a picture is missing, the card says so. Copy prompt copies the words; Download saves each picture. Save the clip as gives the file name. The app does not number props: when a shot needs the tin, attach its sheet last and type one more line, Image 3 is the tin. This card is the hand-off to the video tool.")
STILL = dict(k="shot", path="dr-still-prompt.png", t="No Video Prompt? The Shot Still Gets a Picture Prompt", s="Letters, signs and phone screens are built in the editor: one still picture, and words you type yourself.",
    steps=[("Find the shots you do not film", "The card says: No video prompt, make this in LahLah Video."),
           ("Copy the picture prompt", "One photograph, with an empty area where the words will go."),
           ("Attach the place", "The still is taken in the same room, in the same light."),
           ("Copy the words", "Type them over the picture in LahLah Video. They will be spelled right.")],
    label="LahLah Drama · Prompts, a shot built in the editor", src=APP,
    x="Demonstration. Some shots are not filmed: a letter, a sale notice, a phone screen. AI video tools draw broken letters, so these shots are built in the editor. LahLah Drama still gives you everything for them. The card in this picture is Shot 7 of Episode 4 of The Last Cup, a folded letter. "
      "It holds a prompt for one still photograph, the place to attach, the name to save the picture under, and the exact words to type over it. The prompt asks for a clear, empty area, because the words go there. Make the picture, add it to the shot, and type the words in LahLah Video. Every shot in the list now has a prompt, whether it is filmed or not.")
LOCSET = dict(k="shot", path="dr-locations.png", t="The Location Set: Film the Empty Room First", s="One empty picture per place. Every shot in that room starts from it.",
    steps=[("One card per place", "Lobby, café, office. A new time of day is a new picture."),
           ("Nobody in it, no readable signs", "People come from the character set. Words are typed later."),
           ("Say where the light is", "Window left, lamp above. It must not move between shots."),
           ("Need another angle?", "Press Add extra views: the opposite side, or a background for close-ups.")],
    label="LahLah Drama · Location Set", src=APP,
    x="Demonstration. The Location Set page holds one empty picture for each place in the series, with a prompt you can copy. Nobody is in the picture, because people come from the character set. "
      "Write where the light comes from, and keep it the same in every shot of that room. If a scene happens in the same place at another time of day, make a second picture. A scene that looks both ways, or a close-up, may need another angle: Add extra views writes prompts for a three-quarter view, the opposite side, a background for close-ups and a detail. Each one copies the main picture, so draw the main picture first. Extra views are optional. Leave signs blank: AI tools draw broken letters, so readable words are typed in the editor.")
CHECK = dict(k="shot", path="dr-check.png", t="The Pre-Production Check: Six Green Lines Before You Film", s="LahLah Drama reads your plan and tells you what is missing.",
    steps=[("Story, script, shot list", "The first three lines: is Episode 1 fully decided?"),
           ("Character set, location set", "The next two: does everybody, and every place, have a picture?"),
           ("Prompts", "The sixth: one prompt for every shot you will film."),
           ("Download the pack", "Press Download the Pre-Production Pack (PDF). It holds all six.")],
    label="LahLah Drama · Pre-Production check", src=APP,
    x="Demonstration. The Pre-Production check puts the whole plan on one screen: story, script, shot list, character set, location set and prompts. Each line says pass or tells you what is missing, and takes you to the page where you fix it. "
      "When all six pass, press Download the Pre-Production Pack (PDF). In Lab 3 this screen is your Practical Exam Task 1 screenshot, and the pack is the file you upload.")
# ================================================================ TOPIC 2: Production
HANDOFF = dict(k="flow", t="From Pack to Clip in Five Moves", s="Production is one short routine, repeated for every shot. Nothing is invented today: it was all decided yesterday.",
    steps=[("users", "Attach the people", "The sheet of everybody in the shot, from the character set."),
           ("store", "Attach the place", "The empty room from the location set. Then the prop, if there is one."),
           ("wand", "Paste the prompt", "One prompt, one shot, one clip. Say which picture is which."),
           ("eyecheck", "Judge against the row", "Face, place, action, light. Change ONE thing if it is wrong."),
           ("folder", "Name it and log it", "ep01-shot-06.mp4, and one line in the Prompt Log.")],
    tip="Attached nothing? Then the tool invents the face, the room and the tin, and each clip invents them again.",
    x="Production repeats five moves for every shot. Attach the character sheets of the people in the shot. Attach the empty room from the location set, and the prop sheet if a prop matters. "
      "Paste the prompt and say which picture is which: Image 1 is the woman, Image 2 is the shop, Image 3 is the tin. Judge the clip against its row in the shot list: face, place, action and light. If one thing is wrong, change one line and make it again. "
      "Then save the clip under its shot name and write one line in the Prompt Log.")
CHOOSE = dict(k="table", t="Muse, Higgsfield or ChatGPT: Same Pack, Three Studios", s="Muse is the course default. The prompts, the character set and the location set work in all three.",
    head=["", "Meta Muse (default)", "Higgsfield", "ChatGPT (GPT-6.3 Astra)"],
    body=[("What you get", "Moving clips with people acting", "Moving clips with people acting; you choose the model", "A still, then a camera move made with code. People do not act"),
          ("What it costs", "Free, with a weekly limit", "Credits: four test clips at 480p took 87", "A paid plan that includes GPT-6.3 Astra; no extra credits in the test"),
          ("Clip length", "5 or 10 seconds in the test", "4, 7, 8 and 10 seconds in the test", "Any length: the move is made to fit"),
          ("Voices", "Text to speech; no Singapore accent found", "Voices inside Higgsfield", "You record them in LahLah Video"),
          ("Choose it when", "You are learning, or want no bill", "You need a certain model or a longer take", "You want full control of a still frame")],
    colw=[1.7, 3.4, 3.4, 3.6], hi_col=1,
    src=TOOLS,
    tip="This edition's labs use " + T["name"] + ". The other two editions of this course are free on GitHub.",
    x="Three tools can film the same pack. Meta Muse is the course default: it is free with a weekly limit and makes clips in which people move. Higgsfield also makes moving clips and lets you choose the video model, but every clip costs credits: four test clips at 480p took 87 credits. "
      "ChatGPT with GPT-6.3 Astra draws a still and moves it with code: the camera, the light and the dust move, but people do not act. Pick one and stay with it for an episode, because each tool has its own look. "
      "The figures come from the course tests on 28 November and 24 December 2026. Plans and prices change, so read the screen before you press the button.")
# ================================================================ TOPIC 3: Post-Production
QC = dict(k="cards", t="Quality Check: Watch It Four Times, Four Different Ways", s="You have seen this episode fifty times. Your viewer sees it once, on a bus, with the sound off.",
    items=[("Once with your eyes", "Sound off. Does a jump, a flicker, a sixth finger or a wrong shirt pull you out?", "eye"),
           ("Once with your ears", "Screen down. Can you follow every word? Is the music under the voices?", "megaphone"),
           ("Once on a phone", "Held upright, at arm's length. Is every caption readable and clear of the buttons?", "phone"),
           ("Once with the check", "Let LahLah Video read the length, the gaps, the captions and the size. Fix every red line.", "check")], cols=4,
    tip="Fix the picture, then the sound, then the words. Then export again and watch the exported file, not the timeline.",
    x="Quality check is a separate pass, done after the edit is finished. Watch the episode four times. The first time, turn the sound off and look for anything that breaks the illusion: a jump in light, a changed shirt, a strange hand. "
      "The second time, look away and listen: every word must be clear, and the music must stay under the voices. The third time, play it on a phone held upright and read every caption. The fourth time, let LahLah Video check what a machine checks better than you: length, gaps, captions, size and sound. "
      "Fix what is red, export again and watch the exported file.")
QCAPP = dict(k="shot", path="lv-check.png", t="The Check Tab Reads Your Timeline Before a Viewer Does", s="It finds gaps, long shots and captions in the wrong place. You still judge the story.",
    steps=[("Open Check, on the right", "Under What is this video for? choose Micro drama episode."),
           ("Click a line", "The player jumps to the second where the problem is."),
           ("Press the fix", "Trim to the last shot. Move into the safe area."),
           ("Read the last line yourself", "'Switch on the AI label' is a reminder. Only you can do it.")],
    label="LahLah Video · Check", src=VID,
    x="Demonstration. The Check tab in LahLah Video reads the timeline and lists what it finds: empty gaps, shots held too long, captions that are missing or sit under the app buttons, sound that is too quiet or too loud, and the size and length of the episode. "
      "Click a line to jump to that second, fix it, and check again. It cannot tell you whether the ending works. That is still your job.")
STITCH = dict(k="shot", path="lv-stitch-shots.png", t="Stitch the Shots: File Names Put Them in Order", s="Eight files, eight names, one timeline. ep01-shot-01 goes first because its name says so.",
    steps=[("Import every clip at once", "Then press Add all to the timeline."),
           ("Let the names sort them", "ep01-shot-01, 02, 03: the order of your shot list."),
           ("Look for the hole", "A missing number is a shot you have not filmed."),
           ("Play it once", "Do not touch anything. Find the first second that bores you.")],
    label="LahLah Video · shots in order", src=VID,
    x="Demonstration. When clips carry their shot names, LahLah Video puts them on the timeline in the order of the shot list. A missing number shows you a missing shot. Play the rough cut once without changing anything, and write down the first second that bores you: start cutting there.")
EPISODES = dict(k="shot", path="lv-episodes.png", t="Six Episodes: One Long Video, or a Playlist?", s="A feed wants episodes one by one. YouTube and a client screening want them together. LahLah Video does both.",
    steps=[("Open Video, then Episodes", "Press Add episodes. They line up by episode number."),
           ("Press Play in order", "Watch the joins. Each cliffhanger should run into the next hook."),
           ("Join into one video", "For YouTube or a client, with a short card between episodes."),
           ("Or Save as a playlist", "Numbered MP4s in one folder, ready to upload one by one.")],
    label="LahLah Video · Episodes", src=VID,
    x="Demonstration. When several episodes are finished, add them to LahLah Video. They line up by episode number. Stitch them into one long video for a client screening or for YouTube, with a short card between episodes. "
      "Or save them as a playlist: each episode stays a separate file, numbered and played in order, which is what TikTok and Instagram need. Watch the joins: the cliffhanger of one episode should run straight into the hook of the next.")
FINISH = dict(k="shot", path="lv-cover.png", t="A Cover, a Title, a Name: Make It Look Like a Series", s="Pick the loudest frame. Put the series name and the episode number where no button covers them.",
    steps=[("Open Text, then Cover", "Stop on a face at its worst moment and press Use this frame."),
           ("Type two things", "Series title, episode number. Nothing else."),
           ("Put it at the start", "One second is enough. Save JPG gives you the thumbnail."),
           ("Use it six times", "Same type, same place. Only the picture and the number change.")],
    label="LahLah Video · Cover", src=VID,
    x="Demonstration. LahLah Video makes the cover from a frame of the episode or from a picture. Choose the loudest moment, usually a face. Add the series name and the episode number and keep both inside the safe area. "
      "Save the cover as a picture for the upload page. Use the same type and the same position for all six episodes so that a viewer recognises the series in the feed.")
TITLES = dict(k="shot", path="lv-text.png", t="Words on Screen: Say What the Picture Cannot", s="A name, a place, a time, a threat. If the picture already says it, take the words out.",
    steps=[("Open Text", "Type the words, then pick a style. They land at the playhead."),
           ("Big headline for the hook", "Six words or fewer, on screen while the first shot plays."),
           ("Lower third for a name", "Once, the first time we meet them."),
           ("Drag it, then read it on a phone", "Keep it off the face and inside the safe area.")],
    label="LahLah Video · Text", src=VID,
    x="Demonstration. In LahLah Video open Text, type the words and pick a style. The text lands at the playhead and you drag it into place in the player. Use a big headline over the first shot when the hook needs words, and a lower third the first time we meet a character. "
      "Every readable word in a micro drama is typed here, never generated, because AI tools still draw broken letters. Keep the words off the face and inside the safe area, and read them on a phone at arm's length.")
CREDITS = dict(k="shot", path="lv-credits.png", t="End Credits: Label the AI, Sell the Next Episode", s="Five seconds is enough for an episode. The full roll belongs at the end of the series.",
    steps=[("Open Text, then Credits", "One line each: writer, director, editor, voices."),
           ("Say what is AI", "Keep 'Made with AI'. Then switch on the platform's label too."),
           ("Point to the next one", "'EP 2 · Tomorrow 8 pm' is the last thing they read."),
           ("Card, not Roll", "Five seconds for an episode. Save the roll for the finale.")],
    label="LahLah Video · End credits", src=VID,
    x="Demonstration. Add end credits in LahLah Video: a role and a name on each line, the series title, a line that says the pictures were made with AI, and a line that points to the next episode. "
      "Keep an episode's credits to about five seconds, because every extra second lowers the completion rate. Save the full roll for the last episode or for the long version. A credit line does not replace the platform's own AI label: switch that on when you upload.")
PUBLISH = dict(k="shot", path="lv-publish.png", t="Send It to YouTube, Instagram and TikTok from One Window", s="You check the file, the title and the account. Then you press the button. No robot posts for you.",
    steps=[("Pass the check first", "The window shows its result. Fix the red lines."),
           ("Choose All three at once", "Tick the networks, then press Export and review."),
           ("Read the summary", "Which file, which title, which account."),
           ("You press Publish", "Publishing is public. In class, press Not now.")],
    label="LahLah Video · Export and share", src=VID,
    x="Demonstration. From the Export window an episode can go to YouTube, Instagram and TikTok. LahLah Video can open each upload page for you, or send one file to all three through a posting service that your organisation has set up. "
      "Before anything is sent, a summary shows the file, the title and the account. You confirm it yourself. In class we stop at the summary: Ondeh Days has not approved the episode.")

QUIZ_AT = {3: 1, 4: 2, 6: 3}      # the LMS quiz closes each topic, after its last part
def lms_quiz(s):
    """The end-of-topic quiz slide. The questions and answers are on the LMS only."""
    st = C.STAGES[s - 1]
    return dict(k="flow", t=f"Topic {s} Quiz: Ten Questions, Then You Know", s=f"{st['title']} is done. Prove it to yourself before you move on.",
        steps=[("globe", "Open the LMS", "Sign in to the LMS and open this course."),
               ("book", "Open the Lesson", f"Topic {s}, {st['title']}. The quiz is the last item."),
               ("pen", "Answer ten questions", "About five minutes, on your own. Your notes may stay open."),
               ("loop", "Read every reason", "Each answer tells you why. Wrong ones are the useful ones."),
               ("flag", "Bring one back", "Ask the class about the question that surprised you.")],
        tip="Practice only. It does not count towards your assessment.",
        x=f"The Topic {s} quiz is on the LMS, at the end of the {st['title']} lesson. It has ten questions and takes about five minutes. Every answer comes with a reason. "
          "It is practice and does not count towards the assessment, but the learners who read the reasons walk into the Written Exam calmer.")

_CACHE = {}
def load(n):
    """content_tN regrouped for the three-topic course. Moves happen once, whichever builder asks first."""
    if not _CACHE:
        mods = {k: importlib.import_module(f"content_t{k}") for k in range(1, 7)}
        t3, t4, t5, t6 = mods[3], mods[4], mods[5], mods[6]
        n0 = sum(len(getattr(m, a)) for m in mods.values() for a in ("A", "DEMO1", "B", "DEMO2"))
        t3.B += [_take(t4.A, t) for t in MOVE_B]
        demo = [_take(t4.DEMO1, t) for t in MOVE_DEMO]
        assert n0 == sum(len(getattr(m, a)) for m in mods.values() for a in ("A", "DEMO1", "B", "DEMO2")) + len(demo)
        t3.DEMO2 += demo
        # Topic 1C: the two sets, the pictures for each shot, the pack
        _after(t3.B, "Props and Places Get Sheets Too", LOCSET)
        t3.B += [MATCH]
        _after(t3.DEMO2, "Your Shot List Is Already a Set of Prompts", CLEAR, STILL)
        t3.DEMO2 += [CHECK, PACK]
        # Topic 2
        t4.A += [HANDOFF, CHOOSE]
        # Topic 3
        _after(t5.DEMO1, "LahLah Video: Your Rough Cut Is Already There", STITCH)
        t5.DEMO2 += [QC, QCAPP]
        i = _at(t6.A, "Export and Share: One Window, Five Destinations"); t6.A[i:i] = [EPISODES, FINISH, TITLES, CREDITS]
        _after(t6.A, "Export and Share: One Window, Five Destinations", PUBLISH); s_ = t6.A[_at(t6.A, "Export and Share: One Window, Five Destinations")]
        s_.update(t="Export and Share: One Window, Every Destination", path="lv-export.png", src=VID, x=s_["x"].replace("Five destinations appear: download the MP4, YouTube, YouTube Shorts, TikTok and Instagram Reels.", "Choose where the episode goes: an MP4 on this computer, YouTube, YouTube Shorts, TikTok, Instagram Reels, or all three networks at once through a posting service. The line above the button shows what the quality check found."))
        ui_v4.slides(mods, T["name"].replace("Meta ", ""))
        for m in mods.values():
            for q in ("A", "B", "DEMO1", "DEMO2"):
                ts = [sp["t"] for sp in getattr(m, q)]; assert len(ts) == len(set(ts)), (m.__name__, q)
        _CACHE.update(mods)
    return _CACHE[n]
