"""Topic 1 · The Micro Drama Format (LO1). Slide specs: the deck renders them, the Learner Guide prints them.
Spec keys: k kind, t title, s subtitle, x explanation (speaker notes and Learner Guide text), plus the fields of each kind.
Blocks follow the Lesson Plan rows: A (presentation), DISCUSS, DEMO1, B (presentation), DEMO2, [lab], DEBRIEF."""
from ccdeck import ACC, TEAL, CHAR, PLUM, OLIVE, SOFT, WHITE, INK
import mock_data as M

CLEAR = "E9C9BD"; FACE = "DCEBEA"; CAP = "21201C"

A = [
 dict(k="bignum", t="An $11 Billion Habit, One Minute at a Time",
      s="Micro drama went from platform novelty to a line in the global media forecast. Singapore now trains for it.",
      nums=[("$11B", "global microdrama revenue in 2025", "Omdia expects $14 billion by the end of 2026, with $3 billion from markets outside China."),
            ("1–3 min", "per episode", "Omdia: typically one to two minutes, for vertical, mobile-first viewing. IMDA's programme: one to three minutes."),
            ("50–100", "episodes per project", "What the IMDA-TikTok Microdrama Programme equips participants to develop, each one to three minutes long."),
            ("2", "production tracks", "Live-action, and AI-enabled animation. The programme supports Singapore media professionals.")],
      src="Omdia at Content Americas, reported by Variety, 20 Jan 2026 · IMDA press release, IMDA-TikTok Microdrama Programme, 1 Oct 2026",
      x="Micro drama is a scripted series told in very short vertical episodes. Omdia put its global revenue at 11 billion US dollars in 2025 and expects 14 billion by the end of 2026. "
        "In Singapore, IMDA and TikTok launched a Microdrama Programme on 1 October 2026 with a live-action track and an AI-enabled animation track. "
        "The skill this course builds is the one that programme pays for: telling a serial story on a vertical screen."),
 dict(k="table", t="Not a Short Film. Not a Viral Clip. A Serial.",
      s="Three formats share your phone. Only one is built to make you come back tomorrow.",
      head=["", "Short-form clip", "Micro drama", "Traditional drama"],
      body=[("Unit", "One video that stands alone", "One episode of a series", "One episode of a season"),
            ("Length", "Seconds to a minute", "One to three minutes", "22 to 60 minutes"),
            ("Screen", "Vertical", "Vertical, mobile first", "Horizontal"),
            ("Story", "A moment, a joke or a tip", "One arc cut into many hooks", "Main plot and subplots"),
            ("Why you return", "The feed serves another video", "The cliffhanger left a question", "The schedule and the characters"),
            ("Made by", "One creator, one take", "A small team, or one creator with AI tools", "A crew, a cast and a broadcaster")],
      colw=[1.6, 3.3, 3.7, 3.5], hi_col=2,
      x="A viral clip is complete in itself; nothing pulls you to the next one except the feed. A television drama has time for subplots and asks for half an hour. "
        "Micro drama borrows the serial story from television and the screen and length from short-form video. Each episode is a full unit with its own hook and ending, "
        "and each ending is a reason to watch the next."),
 dict(k="cards", t="Where You Meet Micro Drama Today", s="Four places the same format shows up, each with a different reason to exist.", cols=4,
      items=[("Dedicated drama apps", "ReelShort and DramaBox release series in one-to-two-minute episodes. The first episodes are free; the rest cost coins or a subscription.", "phone"),
             ("Social feeds", "TikTok, Instagram Reels and YouTube Shorts carry serial dramas beside every other vertical video. The feed decides who sees episode 1.", "play"),
             ("Brand series", "A shop, a product or a place becomes the setting of a story. The Kueh Heiress, this course's series, is one of these.", "store"),
             ("AI-made series", "Generated video, voices and stills replace the crew. IMDA's programme names an AI-enabled animation track for exactly this.", "wand")],
      src="ReelShort and DramaBox apps (episode unlock model) · IMDA press release, 1 Oct 2026",
      x="You will meet the format in four places. Dedicated apps sell episodes by unlocking. Social feeds carry serial dramas among all other vertical video. "
        "Brands commission short series in which the product is the setting and not the hero. And creators now make whole series with generative AI. "
        "This course works in the third and fourth: a brand series produced with AI tools."),
 dict(k="beats", t="Anatomy of a 60-Second Episode", s="Five beats, each with one job. Miss one and the viewer's thumb moves.",
      segs=[("HOOK", 0, 3), ("SETUP", 3, 20), ("TURN", 20, 34), ("ESCALATION", 34, 52), ("CLIFFHANGER", 52, 60)], total=60,
      cards_=[("Hook", "One image that asks a question. No greeting, no title card, no recap."),
              ("Setup", "Who wants what, shown fast. Seventeen seconds is generous."),
              ("Turn", "New information changes what the lead wants. It lands before the half-way mark."),
              ("Escalation", "The cost of failing rises and becomes personal."),
              ("Cliffhanger", "Cut on an open question. Never answer it in this episode.")],
      x="Almost every micro drama episode has the same five beats. The hook is an image in the first three seconds. The setup shows who wants what. The turn brings new "
        "information that changes the goal. The escalation raises the cost. The cliffhanger cuts on a question. You will time these beats in a real episode in Lab 1, "
        "and write them for your own episode in Lab 3."),
 dict(k="cards", t="Length, Count and Cadence: Three Numbers You Set Before You Write",
      s="A series is a promise about how much, how many and how often. Decide all three first.", cols=3,
      items=[("How long is an episode?", "One to three minutes is the working range. Shorter suits a brand series and a first project: The Kueh Heiress runs 60 to 75 seconds.", "clock"),
             ("How many episodes?", "The IMDA-TikTok programme plans 50 to 100 episodes per project; a brand series can be far shorter. Fewer episodes need a tighter premise, not a thinner one.", "layers"),
             ("How often do they drop?", "Daily at a fixed time builds a habit. All at once invites a binge and loses the wait. Choose one and print it on every end card.", "calendar")],
      tip="The Kueh Heiress: six episodes of 60 to 75 seconds, daily at 8.00 pm. Episode 1 is planned at 60 seconds, and a finished cut of 55 to 65 passes the checker.",
      x="Before writing, fix three numbers. Episode length: one to three minutes is the working range. Episode count: the IMDA-TikTok programme plans 50 to 100 episodes per "
        "project, and a brand series can be far shorter. Release cadence: a daily drop at a fixed time builds a habit, while releasing everything at once removes the wait that a cliffhanger depends on."),
]

DISCUSS = dict(k="compare", t="Two Openers. Which One Keeps Your Thumb Still?", s="Discuss in pairs for five minutes, then vote. Name the second you decided.",
      left=("Opener A", "eye", ["0:00 A title card: 'Ondeh Days presents'", "0:03 A drone shot of Joo Chiat at sunrise", "0:08 A narrator: 'Since 1978, one family...'",
                               "0:15 We meet Mei Lin at her desk"]),
      right=("Opener B", "bolt", ["0:00 Hands open a dented tin: one recipe card is missing", "0:03 'The one that paid for this shop is gone.'",
                                 "0:08 A man at the shutter holds out a notice", "0:15 '30 days.'"]),
      tip="Opener A explains. Opener B asks. Which question did you want answered, and when did you start wanting it?",
      x="Discussion. Compare two openings of the same story. Opener A introduces the brand and the place before anything happens. Opener B starts on an image that raises a question. "
        "Decide in which second each one won or lost you, and why.")

DEMO1 = [
 dict(k="flow", t="Guided Viewing: Pause at Three Moments", s="Your trainer plays one real episode and stops it three times. Log what you see on the teardown sheet.",
      steps=[("play", "Play once", "Watch straight through. Raise a hand at the second you decided to stay."),
             ("pause", "Pause at the hook", "What is the first image? What question does it ask?"),
             ("pause", "Pause at the turn", "What new information arrived, and what does the lead want now?"),
             ("pause", "Pause at the end", "What question is left open? Would you tap the next episode?"),
             ("list", "Log the beats", "Start time, what we see, what we hear, why you stayed.")],
      tip="The trainer uses an episode of one to three minutes: a Short, or the free first episode of a series.",
      x="Demonstration. The trainer plays one real micro drama episode and pauses at the hook, the turn and the cliffhanger. For each pause, write the timestamp, what is on screen, "
        "what you hear and why you kept watching. This is the method you will use on your own in Lab 1."),
]

B = [
 dict(k="phone", t="Vertical Framing: Faces High, Captions Low, Edges Empty",
      s="A 1080 x 1920 frame is not all yours. The app covers the top, the bottom and the right edge.",
      phones=[dict(cap="Safe zones", bands=[(0, 0.10, "APP TABS: KEEP CLEAR", CLEAR, INK), (0.10, 0.58, "FACES", FACE, INK), (0.60, 0.78, "CAPTIONS", CAP, WHITE),
                                           (0.80, 1.0, "CAPTION, NAME, BAR: KEEP CLEAR", CLEAR, INK)])],
      points=[("user", "Faces in the upper two-thirds", "The eye goes to a face first. Put it where no button will cover it."),
              ("chat", "Captions in the lower middle", "Two lines, large, high contrast, above the app's own caption area."),
              ("alert", "Keep the top 10% and the bottom 20% clear", "A working rule for all three platforms. Each app draws its buttons a little differently, so preview on a phone."),
              ("hand", "Leave the right edge quiet", "Like, comment and share buttons sit on the lower right. Nothing important goes there.")],
      x="A vertical frame is 1080 pixels wide and 1920 tall, and the app covers part of it. Keep faces in the upper two-thirds, captions in the lower middle, and the top tenth, "
        "bottom fifth and lower right edge free of anything the viewer must see. Treat this as a working rule and always preview on a real phone, because each platform places its buttons slightly differently."),
 dict(k="phone", t="Vertical Changes Composition: Stack, Don't Spread",
      s="A wide frame puts two people side by side. A tall frame has room for one face, or for depth.",
      phones=[dict(cap="One face, close", bands=[(0, 1, "", "EFEBE2", INK), (0.62, 0.78, "one line of caption", CAP, WHITE)], dots=[(0.5, 0.3, 0.62, SOFT)]),
              dict(cap="Two people: depth", bands=[(0, 1, "", "EFEBE2", INK), (0.62, 0.78, "near and far", CAP, WHITE)], dots=[(0.36, 0.38, 0.5, SOFT), (0.74, 0.2, 0.2, "B9B4A9")]),
              dict(cap="Object insert", bands=[(0, 1, "", "EFEBE2", INK), (0.26, 0.56, "THE TIN", SOFT, INK), (0.62, 0.78, "what it means", CAP, WHITE)])],
      points=[("user", "Singles beat two-shots", "Film a conversation as alternating close-ups. Each face gets the whole frame."),
              ("layers", "Use depth, not width", "One person near, one far, both in the same column of the frame."),
              ("cube", "Objects earn a shot", "A tin, a notice or a phone fills a tall frame well and carries plot without dialogue.")],
      x="Composition changes when the frame is tall. Two people side by side become two small faces, so film conversations as alternating single close-ups. "
        "When two people must share a frame, place one near and one far. Give important objects their own shot: an object fills a vertical frame well and can carry the plot without a word."),
 dict(k="chart", t="The First Three Seconds Decide the Rest",
      s="Audience retention for one 60-second episode: the share of viewers still watching at each second.",
      cats=[str(i) for i in range(0, 61)], series={"Viewers still watching (%)": M.CURVES[1]},
      takeaways=[("71% stayed past second 3", "Almost three in ten viewers swiped away before the story began. The hook is judged on this number."),
                 ("A slow slope is normal", "Viewers leave steadily through any video. A gentle slope means nothing is wrong."),
                 ("A step is a note on a beat", "After the opening, the sharpest fall is from second 13 to 19. It points at what was on screen then.")],
      src="Course mock data for The Kueh Heiress, Episode 1 (labs/lab-06-publish-and-analyse/data). Illustrative, not a benchmark.", ytitle="% still watching",
      x="Viewing behaviour shows up as a retention curve: the share of viewers still watching at each second. The steepest fall is at the start, when viewers decide whether to stay "
        "or swipe. After that, a gentle slope is normal. A sudden step down marks a moment that lost people, and it tells you which beat to look at. You will read curves like this in Topic 3."),
 dict(k="table", t="Platform Conventions You Cannot Ignore", s="Each rule below comes from the platform's own help pages, checked on 20 November 2026.",
      head=["Convention", "What the platform says or does", "What you do"],
      body=[("Length and shape", "YouTube Shorts: up to 3 minutes, with a square or vertical aspect ratio.", "Export 9:16 at 1080 x 1920 and keep each episode to 3 minutes or less."),
            ("AI disclosure: TikTok", "Creators must label AI-generated content that contains realistic images, audio or video.", "Switch on the AI-generated label for every episode."),
            ("AI disclosure: YouTube", "Disclose AI-generated or altered content that seems realistic, such as a realistic scene that did not occur.", "Tick the altered-content box at upload."),
            ("Captions", "Sound is not guaranteed: a viewer may be muted or somewhere noisy.", "Burn captions into the picture; never rely on the app's captions."),
            ("Episode order", "Feeds serve single videos, often out of order.", "Print the episode number on screen and in the title.")],
      colw=[2.3, 5.4, 4.4],
      src="YouTube Help: Upload YouTube Shorts; Disclosing use of GenAI content · TikTok Support: AI-generated content",
      x="Platforms set rules that shape the format. YouTube Shorts accepts videos of up to three minutes in a square or vertical shape. TikTok requires creators to label AI-generated "
        "content that contains realistic images, audio or video, and YouTube requires disclosure of realistic altered or synthetic content. Two conventions follow from how feeds work: "
        "burn captions into the picture, and print the episode number on screen, because viewers often meet episodes out of order."),
 dict(k="rows", t="Discovery: Every Episode Is Someone's First", dark=True,
      s="The feed may show a stranger Episode 4 before Episode 1. Build each episode to work as a front door.",
      items=[("hash", "Number every episode in the title and on screen", "'The Kueh Heiress · EP 4' tells a newcomer there is more, and where to start."),
             ("image", "Keep one cover style across the series", "Same typeface, same position, a new still. The grid then reads as one show."),
             ("send", "Point to the next episode", "An end card with the release time, and a pinned comment linking the next episode."),
             ("folder", "Group the series", "Use the platform's playlist or series feature so one tap plays the next episode.")],
      x="Discovery mechanics matter because feeds recommend one video at a time. A viewer may see Episode 4 first, so every episode needs the series title and number on screen, "
        "a consistent cover, an end card that says when the next episode arrives, and a playlist or series page that plays episodes in order."),
]

DEMO2 = [
 dict(k="table", t="A Format Sheet for The Kueh Heiress", s="Your trainer fills this in live. In Lab 1 you write your own.",
      head=["Field", "The trainer's choice", "Why"],
      body=[("Episode length", "60 seconds", "Short enough to finish, long enough for five beats"),
            ("Episode count and cadence", "6 episodes, daily at 8.00 pm", "A one-week habit the client can sustain"),
            ("Shape and size", "9:16, 1080 x 1920", "Fits TikTok, Reels and Shorts without cropping"),
            ("Hook deadline", "3 seconds", "The swipe decision is made by then"),
            ("Captions", "Burned in, two lines, inside the safe zone", "Readable with the sound off"),
            ("Convention kept", "Every episode ends on an open question", "It is the engine of the format"),
            ("Convention broken", "No slap scene: the conflict is a recipe", "It suits a heritage brand")],
      colw=[2.8, 4.6, 4.7],
      x="Demonstration. The trainer completes a Format Sheet for The Kueh Heiress: episode length, count, cadence, frame size, hook deadline, caption style, one convention to keep "
        "and one to break on purpose. The sheet becomes the rulebook for every later lab."),
]

DEBRIEF = dict(k="cards", t="Lab 1 Debrief: Keep One Convention, Break One", s="Share with the class in one sentence each. Ten minutes.", cols=3, dark=True,
      items=[("Which second hooked you?", "Name the episode and the exact second. What was on screen?", "clock"),
             ("Which convention will you keep?", "Choose the one your series cannot work without.", "check"),
             ("Which will you break on purpose?", "Say what you gain by breaking it and what you risk.", "bolt")],
      x="Discussion. Share the second your chosen episode hooked you, the convention you will keep and the one you will break on purpose, with the reason.")

# ====================================================================== v2.0 additions (28 Nov 2026; figures checked in courseware/reference/sources-v2.md)
def _after(lst, title, *specs):
    i = next(n for n, sp in enumerate(lst) if sp["t"] == title)
    lst[i + 1:i + 1] = list(specs)

POLL = ("Where Did You Last Watch a Vertical Drama Episode?",
        ["In a drama app such as ReelShort or DramaBox", "In my TikTok or Reels feed", "On YouTube Shorts", "Never. That is why I am here"],
        "Take a show of hands. Whatever the room answers, the point is the same: the format lives on the phone, and the first episode is free everywhere.")

QUOTE = ("AI-generated actors, probably not, but AI-generated roles will.",
         "Sophia Xing, founder of the AI drama studio Plot Party, 2026",
         "VP Land, 4 Aug 2026. Her answer to whether viewers will become fans of AI performers.")

_after(A, "An $11 Billion Habit, One Minute at a Time",
 dict(k="bignum", t="Making One Is Easy. Making One People Finish Is Rare.",
      s="The phone has moved attention to the one-minute episode, and AI has flooded the shelf.",
      nums=[("35.7", "minutes a day in ReelShort", "US users in 2025, against 24.8 minutes for Netflix mobile users (Sensor Tower data, Adjust report)."),
            ("221,900", "AI short and manhua dramas on Douyin", "Released in the first half of 2026 alone (DataEye, reported by 36Kr)."),
            ("0.48%", "passed 100 million views", "1,055 of them. The rest were competent pictures with no reason to watch the next episode.")],
      src="Adjust with Sensor Tower data, PPC Land, 23 Jun 2026; DataEye data, 36Kr, 2026",
      x="Two numbers frame the course. In the United States, ReelShort users spent 35.7 minutes a day in the app in 2025, more than Netflix's mobile users at 24.8 minutes. "
        "And in the first half of 2026, 221,900 AI short dramas and manhua dramas were released on Douyin, of which 1,055, or 0.48%, passed 100 million views. Making a drama is now easy. "
        "Making one that people finish, and come back to, is the skill this course teaches."))

QUIZ = [
 ("A viewer meets your episode in the feed. When do they decide to stay or swipe?",
  ["After the first full minute", "Within about the first three seconds", "When the title card ends", "At the cliffhanger"], 1,
  "Retention falls hardest at the start. Open on a hook image in the first frame: no logo, no recap, no title card."),
 ("How many episodes is each project in the IMDA-TikTok Microdrama Programme built to run?",
  ["One or two", "About 5", "50 to 100, each one to three minutes", "Over 500"], 2,
  "The programme equips participants to develop 50 to 100 episodes of one to three minutes each. A brand series, like the six episodes of The Kueh Heiress, can be far shorter."),
 ("Which frame size do you deliver for a vertical episode?",
  ["1920 x 1080, 16:9", "1080 x 1920, 9:16", "1080 x 1080, 1:1", "1280 x 720, 16:9"], 1,
  "Vertical episodes are 9:16 at 1080 x 1920. Every prompt, project and export in this course uses that frame."),
]

# v2.0 recap poll (house rule, v59 reference deck): a live survey question replaces the clickable MCQ; QUIZ stays as the trainer's recap notes and the LG self-check
RECAP = ('Which Format Rule Will Be Hardest to Keep in Your Series?', ['A hook in the first 3 seconds', 'Faces high, captions in the safe zone', '60 to 75 seconds, no longer', 'One episode a day at a fixed time'])

# ====================================================================== v3.0 (24 Dec 2026): genres, good practice, app demonstrations, prompt demos
import content_v3
content_v3.extend(1, globals())
