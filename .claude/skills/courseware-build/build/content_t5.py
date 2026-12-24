"""Topic 5 · Immersive Editing for Vertical Episodes (LO5). Same spec format as content_t1.py."""
from ccdeck import SOFT, WHITE, INK
VID25 = "LahLah Video, the free course editor by Tertiary Infotech Academy. Screen captured 25 Dec 2026."
CLEAR = "E9C9BD"; FACE = "DCEBEA"; CAP = "21201C"

A = [
 dict(k="statement", big="Immersive means the viewer forgets\nthere were separate clips.", t="Immersive means the viewer forgets there were separate clips.",
      small="Immersive video editing is the craft of making footage, sound and effects feel like one continuous world on a screen held in one hand. "
            "On a phone, that comes from four things: pace, continuity, sound and a consistent look.",
      x="Immersive video editing makes separate pieces of footage, sound and effects feel like one continuous world. On a vertical phone screen, immersion depends on four things: "
        "a pace that never gives the thumb a reason to move, continuity across shots, sound that fills the space and a consistent look."),
 dict(k="flow", t="Assembly: Build the Episode in Five Passes", s="Do not polish shot 1 before shot 8 is on the timeline. Each pass has one job.",
      steps=[("layers", "Rough cut", "Every shot on a 9:16 timeline, in order, untrimmed."), ("clock", "Tighten", "Trim each shot to its beat. The hook ends by second 3."),
             ("eyecheck", "Continuity", "Fix what jumps at the joins: light, colour, eyeline."), ("megaphone", "Sound", "Dialogue, room tone, effects, then music."),
             ("pen", "Finish", "Colour, captions, titles, end card, export.")],
      tip="Play the whole episode after every pass, on a phone if you can. Problems hide at laptop size.",
      x="Assemble an episode in five passes. First a rough cut with every shot in order. Then tighten each shot to its beat. Then fix continuity at the joins. Then build the sound. "
        "Then finish with colour, captions, titles and the export. Play the whole episode after each pass."),
 dict(k="beats", t="Pace: Shot Lengths Are a Rhythm, Not an Average", s="Episode 1 of The Kueh Heiress. Short, long, short: the pattern keeps the eye working.",
      segs=[("1", 0, 3), ("2", 3, 11), ("3", 11, 20), ("4", 20, 27), ("5", 27, 34), ("6", 34, 44), ("7", 44, 53), ("8", 53, 60)], total=60,
      cards_=[("Open fast", "A 3-second hook, then an 8-second shot to let the viewer land."),
              ("Vary the length", "Mix 3-second hits with 9 and 10-second holds. A run of equal shots feels like a slideshow."),
              ("Slow for meaning", "The longest shots carry the photograph and the voice note."),
              ("Close fast", "The final shot is short and cuts on a half-finished word.")],
      tip="Working limits for a 60-second episode: no shot over 10 seconds, average under 8.",
      x="Pace is the rhythm of shot lengths. Open with a short hook and follow it with a longer shot. Vary neighbouring shots so the episode never feels like a slideshow. "
        "Give the longest shots to moments that carry meaning, and close with a short shot. As working limits, keep every shot under ten seconds and the average under eight."),
 dict(k="cards", t="Three Cuts That Keep a Thumb Still", s="Where you cut matters more than how often.", cols=3,
      items=[("Cut on action", "Leave a movement half-finished in one shot and complete it in the next. Darren's hand reaches out; the notice arrives.", "hand"),
             ("Cut on a question", "End a shot the instant the viewer wants to see something else. The gap in the cards; cut.", "question"),
             ("Lead with sound", "Start the next shot's sound a few frames before the picture. The phone buzzes before we see it.", "megaphone")],
      tip="Remove any shot whose only job is to repeat what the last one showed. That is the commonest reason an episode runs long.",
      x="Three kinds of cut hold attention. Cut on action, so a movement begun in one shot finishes in the next. Cut on a question, the moment the viewer wants to see something else. "
        "Lead with sound, starting the next shot's audio just before its picture. And remove any shot that only repeats the previous one."),
]

DISCUSS = dict(k="compare", t="Same Shots, Two Cuts. Which One Holds You?", s="Your trainer plays both. Vote before anyone explains.",
      left=("Cut A · 78 seconds", "pause", ["Every clip plays to its natural end", "The photograph holds for 14 seconds", "Music starts at second 0 and never changes", "Captions appear a beat after the line"]),
      right=("Cut B · 60 seconds", "bolt", ["Each shot ends on its beat", "The photograph holds for 9 seconds, under one line", "Silence until the notice; music enters at the turn", "Captions land with the first word"]),
      tip="Name the second in Cut A where you first wanted to look away. What was on screen?",
      x="Discussion. Compare two cuts of the same shots. Cut A lets every clip play out and runs 78 seconds. Cut B trims each shot to its beat and runs 60. Vote for the one that holds you, then name the second where the other lost you.")

DEMO1 = [
 dict(k="table", t="The Trainer's Edit Decision List for Episode 1", s="Every cut has a reason you can say aloud. If you cannot, the cut is in the wrong place.",
      head=["Shot", "In–out", "Why the cut is there", "Continuity fix"],
      body=[("1", "0–3 s", "The moment the gap is seen: the question is asked", ""),
            ("2", "3–11 s", "Her finger stops at the gap", ""),
            ("4", "20–27 s", "His hand reaches out; the paper finishes the move in shot 5", "Flipped so Darren looks screen-left, towards Mei Lin"),
            ("6", "34–44 s", "The phone buzz starts 10 frames before the cut", "Same warm colour adjustment pasted on shots 2 and 6"),
            ("8", "53–60 s", "Cut to black on the half-finished word", "")],
      colw=[0.9, 1.4, 5.6, 4.2],
      tip="LahLah Video: drag a clip's edge to trim, press S to split, and paste only the look from one clip onto another.",
      x="Demonstration. The trainer assembles Episode 1 on a 9:16 timeline in LahLah Video, trims each shot to the beat sheet and records every cut in an edit decision list with its reason. "
        "Two continuity fixes are logged: a shot is flipped so the eyelines meet, and one colour adjustment is pasted on two shots so they match."),
]

B = [
 dict(k="table", t="Continuity: Hiding the Joins Between Separately Generated Shots", s="Each clip was made alone. The edit is where they agree to be one scene.",
      head=["What jumps", "Why it happens", "The fix in the edit"],
      body=[("Colour and light", "Each generation picks its own white balance", "Paste one colour adjustment on every shot in the scene; lower saturation together"),
            ("Eyeline", "Characters face the same way in both singles", "Flip one shot so they look towards each other"),
            ("Props and costume", "A watch or a sleeve changes between shots", "Crop it out, or cut away to an insert between them"),
            ("Position in the room", "The background shifts", "Use tighter framings; blur or darken the background"),
            ("A cut that still jars", "The eye catches the difference", "Insert a cutaway, or let a sound start before the cut")],
      colw=[2.4, 4.0, 5.7],
      x="Shots generated separately do not match on their own. Fix colour and light by pasting the same adjustment on every shot in a scene. Fix eyelines by flipping a shot. "
        "Hide a changed prop by cropping or by cutting away to an insert. Tighten framings so the background matters less. Where a cut still jars, cover it with a cutaway or a sound that starts before the cut."),
 dict(k="shot", t="Sound Design: Four Layers, Mixed in This Order", path="lv-sound.jpg", s="Build the sound from the most important layer down. Each track has its own fader in the Mixer.",
      steps=[("Dialogue and voice-over", "Set the voices first. Peaks near -6 dB. Every word must be clear on a phone speaker."),
             ("Room tone", "A quiet bed under the whole episode, so silence never drops to digital nothing."),
             ("Sound effects", "Two or three on actions: the lid, the shutter, the phone. Start each a few frames early."),
             ("Music, last", "12 to 18 dB under the dialogue. Bring it in at the turn; take it out for the last line.")],
      label="LahLah Video · Audio and Mixer, The Last Cup, Episode 1", src=VID25,
      x="The screen shows LahLah Video with Audio open on the left and the Mixer on the right. Record voice-over and Import sound effect put sound on the Voice-over and SFX track; Add music fills the Music track. The Mixer has one fader for each track, and Lower music under voice-over is already ticked. "
        "Mix sound in four layers, in order of importance. Dialogue and voice-over first, peaking near minus six decibels. Then a room tone under the whole episode. Then two or three sound effects on actions. "
        "Music last, twelve to eighteen decibels under the dialogue. Check the mix with eyes closed and then on a phone speaker at arm's length."),
 dict(k="phone", t="Colour, Captions and Titles: One Look from First Frame to End Card",
      s="A consistent look tells the viewer every shot belongs to the same story.",
      phones=[dict(cap="Episode frame", bands=[(0, 0.10, "", CLEAR, INK), (0.10, 1, "", "EFEBE2", INK), (0.62, 0.76, "Thirty days, Mei Lin.", CAP, WHITE), (0.80, 1.0, "", CLEAR, INK)], dots=[(0.5, 0.33, 0.6, SOFT)]),
              dict(cap="End card", bands=[(0, 1, "", CAP, WHITE), (0.36, 0.48, "THE KUEH HEIRESS", CAP, WHITE), (0.50, 0.60, "EP 2 · TOMORROW 8PM", "D97757", WHITE)])],
      points=[("image", "One grade for the series", "Warm highlights, teal shadows, slightly lowered saturation. Save it and paste it on every episode."),
              ("chat", "Captions you corrected yourself", "They arrive from your script. Check the timing and every name. Two lines, large, inside the safe zone."),
              ("edit", "Typed text is exact", "The sale notice, the phone screen and the end card are typed in the editor, in one typeface."),
              ("wand", "Effects serve the story", "A slow push on a still, a cut to black. No transitions that announce themselves.")],
      x="Give the series one look. Apply the same colour grade to every shot and every episode. Check the timing of the captions that came from your script, correct names and local words by hand, and keep captions to two large lines inside the safe zone. "
        "Type readable text in the editor in one typeface. Use effects only where they serve the story: a slow push on a still, a cut to black."),
]

DEMO2 = [
 dict(k="flow", t="Caption, Balance, Export: the Last Ten Minutes", s="Your trainer finishes Episode 1 and exports it. Follow the same five steps in Lab 5.",
      steps=[("chat", "Check the captions", "They came from the script. Fix the timing, then 'ondeh' and 'Ah Ma' if you changed them."),
             ("list", "Place them", "Two lines, large, between the faces and the bottom 20%."),
             ("megaphone", "Balance", "Dialogue near -6 dB; music 15 dB below; room tone throughout."),
             ("edit", "End card", "'EP 2 · TOMORROW 8PM', typed, on black."),
             ("download", "Export", "1080 x 1920, 30 fps, MP4 (H.264). Play it on a phone.")],
      tip="python3 scripts/edit_check.py outputs/edit-decision-list.csv → shots: 8   total: 60s   average shot: 7.5s   RESULT: EDIT OK",
      x="Demonstration. The trainer checks the captions that came from the script, places them inside the safe zone, balances dialogue against music, types the end card and exports at 1080 by 1920, "
        "30 frames per second, MP4. The edit check then confirms the length, pace, continuity fix, caption, sound and export settings."),
]

DEBRIEF = dict(k="cards", t="Lab 5 Debrief: Screening and Peer Critique", s="Two rough cuts on the big screen. Critique the cut, not the person.", cols=3, dark=True,
      items=[("Where did you look away?", "Call out the second. The editor writes it down without defending it.", "eye"),
             ("Which join showed?", "Name one cut where two shots did not belong together.", "eyecheck"),
             ("What would you cut?", "One shot or one line the episode does not need.", "pen")],
      x="Discussion. Screen two rough cuts. The class names the second where attention dropped, one join that showed and one shot or line to remove. The editor notes the feedback without defending the cut.")

# ====================================================================== v2.0 additions (28 Nov 2026): cinematic finishing, three ways to edit
def _after(lst, title, *specs):
    i = next(n for n, sp in enumerate(lst) if sp["t"] == title)
    lst[i + 1:i + 1] = list(specs)

POLL = ("The Last Shot Is Mei Lin's Face. How Do You End the Episode?",
        ["Fade slowly to black", "Freeze the frame and drain the colour", "Cut straight to the end card", "Let the clip play out"],
        "There is no single right answer, but the freeze-frame in black and white is the micro drama signature: it stops time at the question.")

_after(B, "Colour, Captions and Titles: One Look from First Frame to End Card",
 dict(k="shot", t="Cinematic Effects That Each Do One Job", path="lv-effects.jpg", s="Every effect here earns its place by telling the viewer something. Skip any that do not.",
      steps=[("Slow zoom on a held shot", "In Effects. The picture grows a little, so a still moment keeps moving."),
             ("Freeze and drain the colour", "More, Freeze frame on the last reaction face, then the Noir filter. Time stops on the question."),
             ("Flash into a flashback", "The Flash transition in and out says 'the past'. Show a name card once, at first sight."),
             ("Slow the turn, hush the reveal", "Drop the speed as the news lands. Cut the music a beat before the line that matters.")],
      label="LahLah Video · Effects, The Last Cup, Episode 1", src=VID25,
      x="The screen shows LahLah Video with Effects open and Slow zoom applied to Shot 5. Cinematic effects are worth adding when each one tells the viewer something. Freeze the last frame on the reaction face and drain the colour, so time stops on the question: Freeze frame is in the More menu, and Noir is under Filters. "
        "Use a white flash in and out of a flashback, with a soft dreamy look between, so the viewer knows it is the past; Flash is under Transitions. Put each character's name on screen the first time we meet them, and never again. "
        "Push in on a held shot with Slow zoom, drop the music a beat before a reveal, and slow the picture as the turn lands. Captions sit above the app buttons, because most people watch with the sound off and the captions carry the story."),
 dict(k="video", t="A Full Episode Assembled: Hook, Flashback, Captions, Music", url="https://youtu.be/HpSCjCTPKqQ",
      s="A published example, not our series: six clips around a slap, a flashback and a will.",
      points=[("Hook first, reason later", "The slap opens the episode; the flashback explains it."),
              ("A dreamy flashback", "A soft look and a white flash in and out mark the jump back in time."),
              ("Clips that continue", "Each clip starts from the last frame of the one before, so the room never jumps."),
              ("Captions, name cards, music", "Added last in the editor, with sound effects on the actions.")],
      tip="Finish in this order: picture, flashback look, captions, name cards, music, sound effects. Each pass is checked before the next.",
      src="Roboverse, 'How to Start Making AI Micro Dramas Before 2027 (Full Guide)', YouTube, 15 Nov 2026 (sponsored by OpenArt)",
      x="This published six-clip episode, from another series, shows the finishing order. It opens on the slap, cuts back to a narrated flashback, then plays the will reading and its twists as one continuous scene "
        "by starting each clip from the last frame of the one before. The edit adds a dreamy look and white flashes around the flashback, then captions, name cards, music and "
        "sound effects. The method works in any editor."))

_after(DEMO1, "The Trainer's Edit Decision List for Episode 1",
 dict(k="table", t="Three Ways to Edit the Same Episode", s="Pick by how much you want to do by hand. The Practical Exam asks for a timeline screenshot, so finish in a timeline.",
      head=["Route", "What you do", "Best for"],
      body=[("CapCut, by hand", "Import the clips and voice files, cut on the 9:16 timeline, add captions, mix and export", "Full control; the route the labs teach and the exam shows"),
            ("LahLah Video, from a hand-off", "Muse's skill writes lahlah-edit.json; every shot lands on the timeline in order, with captions and music", "A fast first assembly you then polish by hand"),
            ("Entirely in Muse", "Muse runs ffmpeg on its own computer from your edit decision list: cuts, dubbed voices, captions, export", "A rough cut in minutes; you still watch every cut")],
      colw=[3.0, 5.4, 3.7],
      tip="Whatever the route, the edit decision list records every cut and its reason. The checker reads the list, not the tool.",
      x="Three routes lead to the same episode. In CapCut you build the timeline by hand, which gives full control and is the route the labs teach. In LahLah Video, the course's free "
        "editor, the micro_drama_edit skill writes a hand-off file and every shot lands on the timeline in order, ready to polish. Or stay entirely in Muse, which has its own computer "
        "with ffmpeg: give it the edit decision list and it cuts, dubs the voice files, burns in captions and exports. Muse cannot watch or listen, so in every route you check each cut."),
 dict(k="shot", t="Muse Cut the Rough Cut on Its Own Computer", path="muse-rough-cut.png",
      s="One message, about 13 minutes: two shots, a dubbed line, a caption, a freeze and the end card, at 1080x1920.",
      steps=[("Give it the decision list", "Which clip, in and out points, where each voice file starts, the caption and the ending."),
             ("Read its report", "1080x1920, 24 fps, 10 s. Loudness -15.8 LUFS: it said so rather than claim -14."),
             ("Watch it yourself", "Muse checks frames and numbers. Only you can hear whether the line lands on her lips."),
             ("Fix one thing", "'Make the caption larger and start the line 0.3 s later.' Muse re-renders only that.")],
      label="Course test in Meta Muse, 28 Nov 2026 · rough cut frames at 0:01, 0:04, 0:08 and 0:09",
      x="In the course test Muse assembled a rough cut from one message: Shot 1 trimmed to three seconds, Shot 6 with its own sound replaced by Mei Lin's voice file, a caption "
        "inside the safe zone, a one-second freeze and a black end card, exported at 1080 by 1920. It reported the loudness honestly at -15.8 LUFS instead of the -14 asked for, "
        "and said pushing further would clip the peaks. Muse checks frames and measures sound but cannot watch or listen, so you watch the result and ask for one fix at a time."))

_after(B, "Sound Design: Four Layers, Mixed in This Order",
 dict(k="rows", t="Fix Only What Is Broken", dark=True, s="A clip with two bad seconds is not a bad clip. Keep what works.",
      items=[("search", "Name the exact seconds", "'From 0:14 to 0:16 the receptionist stops talking for no reason.'"),
             ("chat", "Describe the fix in plain words", "'Add a clear head shake from Daniel just before she stops.' Muse remakes that shot only."),
             ("video", "Remake a short shot, not the scene", "Two wrong seconds become a new four-second shot cut into the edit."),
             ("check", "Compare before and after", "Play both takes side by side. Keep the better one and log the change.")],
      x="When a clip has a mistake, fix only the mistake. Name the exact seconds, describe the fix in plain words, and regenerate a short new shot for those seconds rather than the "
        "whole scene. Compare the two versions side by side, keep the better one and log the change. Everything that already works stays as it is."))

QUIZ = [
 ("How do you tell the viewer a scene is a flashback, with no caption?",
  ["Turn the volume up", "A white flash in and out, with a soft dreamy look between", "Play it in reverse", "Make it horizontal"], 1,
  "The flash and the change of look say 'the past' instantly, and the second flash brings the viewer back."),
 ("When does a character's name card appear?",
  ["In every scene they are in", "The first time we meet them, and never again", "Only in the trailer", "At the end of the episode"], 1,
  "A name card helps the viewer once. Repeating it clutters the frame and slows the episode."),
 ("Two seconds of a 15-second clip are wrong. What do you do?",
  ["Regenerate the whole scene", "Remake a short new shot for those seconds and cut it in", "Leave it: viewers will not notice", "Delete the clip"], 1,
  "Fix only what is broken. It costs less and keeps everything that already works."),
]

# v2.0 recap poll (house rule, v59 reference deck): a live survey question replaces the clickable MCQ; QUIZ stays as the trainer's recap notes and the LG self-check
RECAP = ('Which Finishing Touch Did Your Episode 1 Use?', ['Freeze-frame in black and white', 'White flash into a flashback', 'Name cards at first sight', 'Silence before the reveal'])

# ====================================================================== v3.0 (24 Dec 2026): genres, good practice, app demonstrations, prompt demos
import content_v3
content_v3.extend(5, globals())
