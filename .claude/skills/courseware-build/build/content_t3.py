"""Topic 3 · Scripting and Shot Planning (LO3). Same spec format as content_t1.py."""
import mock_data as M

_SH = M.SHOTS
def _frames(rows):
    return [(f"SHOT {n} · {a}–{b}s", fr if fr in ("ECU", "CU", "MCU", "MS") else "insert", act[0].upper() + act[1:], cov) for n, a, b, fr, subj, act, loc, snd, cov in rows]

A = [
 dict(k="compare", t="Dialogue at Speed: Say Less Than the Picture", s="At 60 seconds you can afford about 90 spoken words. Every one must move the story or reveal a person.",
      left=("Too slow (41 words)", "pause", ["'This tin belonged to my grandmother, who started this shop in 1978.'", "'She kept all her recipes in it, and now that she has passed away it belongs to me.'",
                                           "'But it looks like one of the recipe cards is missing.'"]),
      right=("At speed (15 words)", "bolt", ["PICTURE: the lid lifts; one gap in the cards", "'Ah Ma left me forty-one recipes.'", "'The one that paid for this shop is gone.'"]),
      tip="The picture carries who, where and what. The line carries what the picture cannot: why it matters.",
      x="Dialogue in micro drama has no time to explain. A 60-second episode holds about 90 spoken words. Let the picture show who, where and what, and use the line for what a "
        "picture cannot show: why it matters. The slow version tells us three things we can already see. The fast version says only what is new."),
 dict(k="cards", t="Six Rules for Lines That Carry Story", s="Read every line aloud against a stopwatch. Then apply these in order.", cols=3,
      items=[("Twelve words or fewer", "A longer line outlasts its shot and is hard to lip-sync.", "hash"),
             ("Never describe the picture", "If we can see it, do not say it. Cut the line or change it.", "eye"),
             ("Each line does one job", "Move the plot, or reveal the speaker. Not both, not neither.", "target"),
             ("Enter late, leave early", "Start the scene after the greeting. End it before the goodbye.", "clock"),
             ("End on the unfinished", "The last line of an episode is cut off or asks. 'Don't trust Vivian...'", "bolt"),
             ("Sound like someone", "Singapore English is welcome. One 'lah' in the right mouth says more than a paragraph.", "chat")],
      x="Six rules make lines carry story at speed. Keep each line to twelve words or fewer. Never say what the picture shows. Give each line one job: plot or character. "
        "Enter the scene late and leave early. End the episode on a line that is cut off or asks a question. And let people sound like themselves."),
 dict(k="table", t="The Beat Sheet: Your Episode on One Page", s="Five rows, timed to the second. If it does not fit this table, it does not fit the episode.",
      head=["Beat", "Seconds", "What happens", "Purpose"],
      body=[(b.upper(), f"{a}–{c}", w, p) for b, a, c, w, p in M.BEATS1], colw=[1.7, 1.2, 5.6, 3.6],
      tip="The turn begins between second 20 and 30 in a 60-second episode. Later than that and the middle sags; you will see it in the retention curve.",
      x="A beat sheet is the episode on one page: five beats with start and end times, what happens in each and what the beat is for. Time it before you write dialogue. "
        "In a 60-second episode the hook takes three seconds, the turn lands near the middle and the cliffhanger takes the last five to eight seconds."),
 dict(k="flow", t="Scene Breakdown: From One Arc Row to a Script", s="The same four moves turn any row of your series bible into a shootable episode.",
      steps=[("route", "Arc row", "Hook, turn, cliffhanger and the open question, from the bible."),
             ("clock", "Beat sheet", "Five timed beats that add up to the episode length."),
             ("pen", "Script", "Time, line, speaker. Ninety words. Then cut a third."),
             ("camera", "Shot list", "One row per shot, each with a coverage decision."),
             ("check", "Check", "Read it aloud with a stopwatch; run the shot check.")],
      tip="Write in this order. Dialogue written before the beat sheet is always too long.",
      x="A scene breakdown moves in a fixed order: the arc row from your bible, then a timed beat sheet, then the script, then the shot list. Do not start with dialogue. "
        "Lines written before the beats are timed are always too long, and cutting them later costs more than writing them short."),
]

DISCUSS = dict(k="prompt", t="Read-Aloud Test: Which Line Can Go?", s="In pairs: cut this 85-word scene to 45 words or fewer. Three minutes. Read your version aloud.",
      text="DARREN: Good evening, Mei Lin. I am sorry to come so late at night.\n"
           "MEI LIN: It's fine, Darren. What is this about?\n"
           "DARREN: As you know, my father owns this shophouse, and he has decided to sell it.\n"
           "MEI LIN: Sell it? But my grandmother rented this place for forty-eight years!\n"
           "DARREN: I know, and I am very sorry, but the sale will complete in thirty days from today.\n"
           "MEI LIN: Thirty days? That is not enough time. Who is the buyer?\n"
           "DARREN: I am afraid I am not allowed to tell you that.",
      side=[("eye", "Cut what we can see", "The hour, the place, who they are."), ("clock", "Enter late", "Start on the notice, not on 'Good evening'."),
            ("target", "Keep what is new", "Thirty days. Sold. He cannot say to whom.")], label="SCENE  ·  85 spoken words  ·  cut to 45",
      x="Discussion. Cut an 85-word scene to 45 words or fewer and read it aloud. Remove greetings and anything the picture shows. Keep only what is new: the shop is sold, in thirty days, to a buyer he cannot name.")

DEMO1 = [
 dict(k="storyboard", t="Episode 1 as Eight Vertical Shots", s="Your trainer turns the beat sheet into a shot list and decides, shot by shot, what the video model makes.",
      frames=_frames(_SH),
      tip="Four shots are generated, one is implied by sound, and three are built in the editor: the photograph, the notice and the phone screen.",
      x="Demonstration. The trainer converts the Episode 1 beat sheet into eight vertical shots. Each shot has a framing, one subject, one action and a coverage decision: generate, imply or editor. "
        "Anything the viewer must read, such as the sale notice, the phone screen and the end card, is built in the editor."),
]

B = [
 dict(k="table", t="The Shot List Is the Contract with Tomorrow", s="Nine columns. Fill them today and tomorrow's prompts almost write themselves.",
      head=["Column", "What goes in it", "What it decides tomorrow"],
      body=[("shot, start, end", "Number and timing; no shot longer than 10 seconds", "Generated clips are short; long takes break"),
            ("framing", "ECU, CU, MCU, MS or insert", "Tall frames favour close framings"),
            ("subject", "ONE character or ONE object", "Two faces in a frame is where consistency fails"),
            ("action", "ONE action", "Two actions blur into neither"),
            ("location", "Named the same way every time", "The same words produce the same place"),
            ("sound", "Dialogue, voice-over, effect or music", "Sound can carry a beat the picture skips"),
            ("coverage", "generate, imply or editor", "Decides what you spend generation on")],
      colw=[2.3, 4.9, 4.9],
      x="A shot list has one row per shot. Give each shot a number and timing, a framing, one subject, one action, a location named the same way every time, its sound and a coverage decision. "
        "One subject and one action per shot is the rule that most improves AI-generated video."),
 dict(k="cards", t="Coverage: Generate It, Imply It or Build It in the Editor", s="You do not need to generate everything the script mentions. Choose the cheapest way to make the viewer believe it.", cols=3,
      items=[("Generate", "The video model makes the shot. Use it for faces, hands, objects and mood: what must be seen.", "wand"),
             ("Imply", "A sound, a reaction or a cutaway tells it. A door slam over a close-up is a person leaving. Nothing new is generated.", "eyecheck"),
             ("Editor", "Typed in LahLah Video: notices, phone screens, signs, title cards, the end card. Text is always exact.", "edit")],
      tip="Episode 1: four shots generated, one implied, three built in the editor. Fewer generated shots means fewer consistency problems.",
      x="Coverage planning decides how each moment reaches the screen. Generate what must be seen. Imply what sound, a reaction or a cutaway can tell. Build readable text in the editor. "
        "The fewer shots you generate, the fewer chances there are for a face or a room to change between shots."),
 dict(k="compare", t="Write to What the Tools Can Shoot", s="The picture as at 20 November 2026. The list will shift; the habit of testing before you plan will not.",
      left=("Works well today", "check", ["One character, one action, 3 to 10 seconds", "Close-ups and inserts of hands and objects", "Slow camera moves and atmosphere: steam, rain, light through shutters",
                                          "A still image with a slow push-in, under voice-over"]),
      right=("Plan around it", "alert", ["Readable text: type it in the editor", "Two people interacting: cut two singles", "The same face across shots: one character sheet, attached every time",
                                         "Long lines in lip-sync: keep lines short or put them over a reaction"]),
      tip="Before you lock a shot list, generate one test shot of the hardest row. If it fails three times, rewrite the shot, not the prompt.",
      x="Write the script to what the tools can produce. Today they handle one character doing one thing for a few seconds, close framings, slow camera moves and atmosphere. "
        "They struggle with readable text, two people interacting in one frame, the same face across shots, and long lines of lip-synced speech. Plan around those and the episode becomes producible."),
]

DEMO2 = [
 dict(k="table", t="Two Shots the Tools Cannot Shoot, Rewritten", s="Your trainer fixes the shot list, then runs shot_check.py.",
      head=["As first written", "The problem", "Rewritten"],
      body=[("MS two-shot: Darren hands Mei Lin the sale notice and she reads it aloud", "Two people, two actions, readable text",
             "Shot 4: Darren holds out a blank sheet (generate). Shot 5: the notice, typed (editor). Shot 6: Mei Lin's reaction (generate)."),
            ("CU: Mei Lin's phone shows 'Voice message from Ah Ma, 0:42' and she presses play", "Readable text on a generated screen; fine finger work",
             "Shot 7: a phone screen with a waveform, built in the editor, with Ah Ma's voice over it.")],
      colw=[4.0, 3.0, 5.1],
      tip="python3 scripts/shot_check.py outputs/shot-list.csv → shots: 8   total: 60s   generate: 4   imply: 1   editor: 3   RESULT: SHOT LIST OK",
      x="Demonstration. The trainer rewrites two shots. A two-shot in which one character hands a notice to another becomes three: a single of Darren with a blank sheet, the notice typed in the editor, "
        "and a single of Mei Lin reacting. A phone screen with readable text becomes an editor-built screen under a voice-over. The shot check then passes."),
]

DEBRIEF = dict(k="cards", t="Lab 3 Debrief and Day 1 Recap: Can Your Partner Shoot It?", s="Swap shot lists. Mark any shot your partner cannot generate tomorrow.", cols=3, dark=True,
      items=[("Mark the risky shot", "Circle one shot with two people, two actions or readable text.", "alert"),
             ("Offer the rewrite", "Split it, imply it or send it to the editor. Say which.", "pen"),
             ("Day 1 in one line", "Format, story, script: which of the three will you still be fixing tonight?", "flag")],
      x="Discussion. Swap shot lists with a partner, circle the shot most likely to fail in generation and propose a rewrite. Then recap Day 1 in one line each.")

# ====================================================================== v2.0 additions (28 Nov 2026): shot sizes, angles, moves, storyboard first
def _after(lst, title, *specs):
    i = next(n for n, sp in enumerate(lst) if sp["t"] == title)
    lst[i + 1:i + 1] = list(specs)

POLL = ("A Character Hears Bad News. Where Do You Put the Camera?",
        ["Wide, so we see the whole room", "Close on her face, and hold", "On the person delivering the news", "On the object the news is about"],
        "All four are valid, and each gives a different feeling. Most micro dramas choose B, then cut to D. Today you learn to choose on purpose.")

QUOTE = ("Pictures take seconds and video takes minutes. Never make a video until the storyboard is right.", None, None)

_after(B, "The Shot List Is the Contract with Tomorrow",
 dict(k="angles", t="Shot Size and Angle Set the Feeling Before Anyone Speaks",
      s="Eight frames you will write into your shot list. Each one tells the viewer how to feel.",
      items=[("WS", "Wide shot", "Where we are and who is alone. Use once, to set the place."),
             ("MS", "Medium shot", "Body language and hands. The working shot of a conversation."),
             ("CU", "Close-up", "One face fills the top of the frame. The default for a vertical screen."),
             ("ECU", "Extreme close-up", "Eyes or a hand. Tension at its peak: the cliffhanger shot."),
             ("OTS", "Over the shoulder", "Two people in one conflict, one face clear, one shoulder dark."),
             ("LOW", "Low angle", "Camera below the eyes: this person holds the power."),
             ("HIGH", "High angle", "Camera above: this person is small, trapped or losing."),
             ("TOP", "Top-down", "Straight down on hands and objects: the tin, the cards, the gap.")],
      tip="Vertical video favours the close-up: a face is the only thing a phone shows well at arm's length.",
      x="Shot size and camera angle set the feeling of a moment before a word is spoken. A wide shot places the viewer; a medium shot shows hands and body language; a close-up "
        "fills the vertical frame with one face; an extreme close-up holds the eyes or a hand at the height of tension. An over-the-shoulder shot puts two people in one conflict. "
        "A low angle makes a character powerful, a high angle makes them small, and a top-down shot turns hands and objects into a clue."),
 dict(k="rows", t="Cut Closer as the Stakes Rise, and Hold on the Face",
      s="Tension is built by moving the camera in, shot by shot, until only the face is left.",
      items=[("eye", "Start wider, end tighter", "From the sale notice on, Episode 1 moves from MS to CU. The last shot holds on Mei Lin's eyes as the voice note cuts off."),
             ("user", "Cut to the listener, not the speaker", "The reaction carries the drama. Darren reads the notice; we watch Mei Lin's face take it in."),
             ("pause", "Hold one beat longer than is comfortable", "A face that keeps reacting after the line ends is where the viewer feels it."),
             ("search", "Insert the object that matters", "A top-down insert of the gap in the cards says 'missing' with no words at all.")],
      x="Close-ups build tension. Start a scene wider and move in shot by shot as the stakes rise, so that the most important moment is the tightest frame. Cut to the person "
        "hearing the news rather than the person saying it, hold the reaction a beat longer than feels comfortable, and use an insert of the key object to say what words would "
        "otherwise have to explain. End the episode on a face."),
 dict(k="cards", t="Camera Moves Make a Simple Shot Cinematic",
      s="A still camera reads as AI. Give most shots one deliberate move, written into the prompt.", cols=3,
      items=[("Slow push-in", "The camera creeps towards a face as she realises. Rising tension.", "target"),
             ("Pull-back reveal", "Start on a detail, pull back to show who else is in the room.", "eye"),
             ("Whip pan", "A fast swing to a new person or sound. Surprise.", "bolt"),
             ("Orbit", "The camera circles two people in a standoff. Pressure.", "loop"),
             ("Handheld", "Small, nervous shake when a scene loses control.", "hand"),
             ("Locked-off", "Dead still, on purpose, for a confession or a cold threat.", "lock")],
      tip="One move per shot. Two moves in four seconds and the model invents its own cut.",
      x="A camera that never moves is one of the quickest signs of AI video. Give most shots one deliberate camera move and write it into the prompt: a slow push-in for a "
        "realisation, a pull-back to reveal who else is present, a whip pan for surprise, an orbit for a standoff, a handheld shake when control is lost, and a locked-off frame "
        "when stillness itself is the point. One move per shot keeps the model from inventing cuts."))

_after(DEMO1, "Episode 1 as Eight Vertical Shots",
 dict(k="video", t="Storyboard First: a Daily Episode Workflow in Muse", url="https://youtu.be/nkv2LINrwxE",
      s="Plan the show once, then make an episode a day. The storyboard is where every choice is made, before any video is made.",
      points=[("One folder per show", "A show brief, an outline and show notes that Muse reads before every episode."),
              ("A storyboard page", "Picture, camera move, action and line for every shot, checked before any video."),
              ("Check every face", "Muse and you compare each frame with the reference sheets."),
              ("Clip list shown first", "Muse lists every clip and voice line and waits for a yes.")],
      tip="Spend the most effort on Episode 1: it has to hook. Keep the same sheets and film look in every later episode.",
      src="Andy Lo, 'Micro Dramas Made $11B. Make One a Day With Claude (Full Workflow)', YouTube, 31 Oct 2026",
      x="A daily workflow in Muse starts by setting up the show once: a show brief, an outline of the coming episodes and a show-notes file that records who knows what and who holds which prop. "
        "Each day Muse writes the episode, checks it against five story rules, turns it into a shot list, draws every shot as a storyboard picture, checks every face against the "
        "reference sheets, and lists the clips for your approval before any video is made. The micro_drama_showrunner skill in labs/skills/ follows this loop; the method comes from a public tutorial, and the course runs the same loop in Muse."),
 dict(k="table", t="Five Production Rules That Go into Every Shot", s="Each rule fixes a failure seen in real AI video tests.",
      head=["Rule", "Why", "Write it like this"],
      body=[("One action per shot", "Four story moments in one 10-second clip and the model chooses its own cuts", "ACTION: she lifts the lid. (Nothing else.)"),
            ("Name everyone, then 'and nobody else'", "Otherwise a stranger walks into the frame", "CAST: Mei Lin, and nobody else."),
            ("Lines as voice files", "Muse Video's own speech came out quiet and late", "VOICE FILE: 'Thirty days, Mei Lin.' as a Muse voice, dubbed in the edit."),
            ("The previous frame as reference", "People and props stay where they were", "Attach shot 2's frame when you draw shot 3."),
            ("Fix only what is broken", "Regenerating a whole scene uses your Muse limit and puts what already works at risk", "Remake the two bad seconds as a short new shot.")],
      colw=[3.0, 4.4, 4.7],
      x="Five production rules prevent the most common failures. Give each shot one action. Name everyone who appears and add 'and nobody else'. Write the exact lines and add "
        "'spoken in English exactly as written'. When drawing a storyboard frame, attach the previous frame so people and props stay in place. And fix only what is broken: "
        "if two seconds are wrong, make a short new shot for those two seconds."))

QUIZ = [
 ("Which shot builds the most tension at the cliffhanger?",
  ["A wide shot of the whole shop", "An extreme close-up on her eyes, held one beat", "A drone shot of Joo Chiat", "A medium shot of two people talking"], 1,
  "Move closer as the stakes rise and end on the tightest frame: a face, held a beat longer than is comfortable."),
 ("A low-angle shot of Vivian tells the viewer that...",
  ["Vivian is losing", "Vivian holds the power in this scene", "The scene is a flashback", "Vivian is far away"], 1,
  "A camera below the eyes makes a character look powerful. A high angle does the opposite."),
 ("Why storyboard with still pictures before making any video?",
  ["Stills look better on TikTok", "A picture is cheap to fix and a video clip is not", "The video model needs no reference", "Storyboards replace the shot list"], 1,
  "Make your choices at the cheapest point: redrawing a frame takes seconds, regenerating a clip takes minutes and your usage limit."),
]

# v2.0 recap poll (house rule, v59 reference deck): a live survey question replaces the clickable MCQ; QUIZ stays as the trainer's recap notes and the LG self-check
RECAP = ('Which Shot Will Be Hardest to Get from the AI Tools?', ['The extreme close-up on the eyes', 'The over-the-shoulder confrontation', 'The top-down insert of the tin', 'A slow push-in that ends on a face'])

# ====================================================================== v3.0 (24 Dec 2026): genres, good practice, app demonstrations, prompt demos
import content_v3
content_v3.extend(3, globals())
