"""Topic 6 · Publishing and Performance Analysis (LO6). Same spec format as content_t1.py."""
import mock_data as M

_C = M.CURVES; _S = M.SUMMARY
def _pct(e, s): return f"{_C[e][s]:.0f}%"
def _eng(e): return f"{(_S[e]['likes'] + _S[e]['comments'] + _S[e]['shares']) / _S[e]['views'] * 100:.1f}%"
_MOCK = "Course mock data for The Kueh Heiress, Episodes 1 to 3 (labs/lab-06-publish-and-analyse/data). Illustrative, not a benchmark."

A = [
 dict(k="table", t="Export Once, Deliver to Three Platforms", s="One master file serves all three feeds if you export to these settings.",
      head=["Setting", "Use", "Why"],
      body=[("Shape and size", "9:16, 1080 x 1920", "Fills a phone screen; YouTube Shorts accepts square or vertical video"),
            ("Length", "3 minutes or less; this series runs 60 to 75 seconds", "YouTube Shorts accepts up to 3 minutes"),
            ("Format", "MP4 (H.264), 30 frames per second, stereo audio", "Accepted for upload by all three platforms"),
            ("Captions", "Burned into the picture", "They survive every platform and every re-post"),
            ("AI disclosure", "Label on at upload", "Required by TikTok and YouTube for realistic AI-generated content"),
            ("File name", "kueh-heiress-ep1.mp4", "Series, episode, no spaces: you will have six of these")],
      colw=[2.2, 4.6, 5.3],
      src="YouTube Help: Upload YouTube Shorts; Disclosing use of GenAI content · TikTok Support: AI-generated content (checked 20 Nov 2026). Check each platform's current upload page before you publish.",
      x="Export one master file for all three platforms: a 9:16 frame at 1080 by 1920, three minutes or less, MP4 at 30 frames per second, with captions burned into the picture. "
        "Switch on the AI disclosure at upload, and name files by series and episode. Platform requirements change, so check the upload page before you publish."),
 dict(k="cards", t="The Publishing Pack: Five Things Around the Video", s="Viewers judge these before they see a frame of your episode.", cols=5,
      items=[("Title", "States the hook, with the episode number. 40 characters or fewer. No spoiler.", "pen"),
             ("Cover frame", "One clear face or object, chosen from the episode. The same layout all series.", "image"),
             ("Caption", "The first line ends on a question. It must match what the episode delivers.", "chat"),
             ("Hook check", "The first 3 seconds play without sound or context. Do they still ask a question?", "bolt"),
             ("Pinned comment", "Points to the next episode and says when it arrives.", "send")],
      tip="A title that promises what the episode does not deliver wins the tap and loses the next six episodes.",
      x="A publishing pack surrounds the video: a title that states the hook and the episode number, a cover frame chosen from the episode, a caption whose first line ends on a question, "
        "a check that the first three seconds work without sound, and a pinned comment that points to the next episode. Never promise in the title what the episode does not deliver."),
 dict(k="table", t="Three Numbers Tell You What Happened", s="Three numbers, and the curve behind them. Platforms name them differently; these are the definitions this course uses.",
      head=["Metric", "Definition", "What it judges", "Episode 1"],
      body=[("Viewed vs swiped away", "Share of viewers still watching at second 3", "The hook, the cover frame and the title", _pct(1, 3)),
            ("Completion rate", "Share still watching at the last second", "The whole structure, and whether the cliffhanger was reached", _pct(1, 60)),
            ("Engagement rate", "(Likes + comments + shares) divided by views", "Whether the episode gave people something to react to", _eng(1)),
            ("Retention curve", "Share still watching at every second", "Each beat, timed to the second", "see next slide")],
      colw=[2.4, 4.2, 3.9, 1.6],
      src=_MOCK + " YouTube Studio labels the first metric 'Viewed vs swiped away' for Shorts.",
      x="Three numbers summarise an episode. Viewed versus swiped away is the share of viewers still watching at second three; it judges the hook, the cover and the title. "
        "Completion rate is the share still watching at the end; it judges the structure. Engagement rate is likes, comments and shares divided by views. "
        "The retention curve shows the share still watching at every second and lets you judge each beat."),
 dict(k="chart", t="Three Episodes, Three Curves, Three Different Problems",
      s="Retention for Episodes 1 to 3. Each line loses viewers in a different place.",
      cats=[str(i) for i in range(0, 59)], series={"Episode 1": _C[1][:59], "Episode 2": _C[2][:59], "Episode 3": _C[3][:59]},
      takeaways=[("Episode 1: a step at 13 to 19 s", "A good hook (71% stay), then 11 points lost in six seconds of the setup."),
                 ("Episode 2: a slide at 28 to 34 s", "The middle sags: 11 points lost in six seconds, before the turn arrives."),
                 ("Episode 3: lost at the start", "Only 52% remain at second 4, and a second step falls at 43 to 49 s.")],
      src=_MOCK + " Chart shows seconds 0 to 58.", ytitle="% still watching",
      x="Three episodes show three patterns. Episode 1 hooks well, then loses eleven points in six seconds during the setup. Episode 2 slides in the middle, losing eleven points in six seconds before its turn arrives. "
        "Episode 3 loses almost half its viewers in the first four seconds and drops again late. Each pattern points to a different kind of problem."),
]

DISCUSS = dict(k="compare", t="What Does Each Curve Say About Structure?", s="In pairs, read the two descriptions. Is the problem the hook, the middle or the ending?",
      left=("Curve X", "chart", ["85% still watching at second 3", "A steady fall to 30% by second 30", "Flat from there to the end", "High share rate among those who finish"]),
      right=("Curve Y", "chart", ["48% still watching at second 3", "Almost flat from second 3 to the end", "42% complete the episode", "Low views, high follow rate"]),
      tip="Curve X: a strong hook and a weak middle. Curve Y: a strong episode almost nobody chose to start. Which is cheaper to fix?",
      x="Discussion. Curve X keeps 85% at second three and then falls steadily to 30% by the half-way mark: a strong hook and a weak middle. "
        "Curve Y loses half its viewers by second three but then stays nearly flat: a strong episode with a weak opening or cover. Decide which is cheaper to fix.")

DEMO1 = [
 dict(k="table", t="Reading the Analytics Pack: Numbers First, Causes Second", s="Your trainer runs retention_report.py, then marks each drop on the beat sheet.",
      head=["Episode", "Viewed vs swiped (3 s)", "Completion", "Engagement", "Steepest drop after the opening"],
      body=[("1 · The Tin", _pct(1, 3), _pct(1, 60), _eng(1), "13 to 19 s: minus 11 points"),
            ("2 · The Offer", _pct(2, 3), _pct(2, 62), _eng(2), "28 to 34 s: minus 11 points"),
            ("3 · Half a Card", _pct(3, 3), _pct(3, 58), _eng(3), "43 to 49 s: minus 9 points (and only 52% remain at second 4)")],
      colw=[2.2, 2.4, 1.7, 1.8, 4.0],
      tip="python3 scripts/retention_report.py data/analytics-ep1-3.csv. Or paste both tables into your AI assistant and ask for numbers only.",
      src=_MOCK,
      x="Demonstration. The trainer runs the retention report on the analytics pack and reads the numbers before discussing causes: the share still watching at second three, the completion rate, "
        "the engagement rate and, after the opening three seconds, the steepest drop for each episode. The fall in the first three seconds is read separately, as viewed versus swiped away."),
]

B = [
 dict(k="table", t="Where They Left, and What Was on Screen", s="A drop is only a number until you put it beside the beat sheet. The opening fall is the swipe decision; the drops below come after it, except where the opening itself is the problem.",
      head=["The drop", "On screen in those seconds", "Cause", "Kind"],
      body=[("EP 1 · 13 to 19 s", "A slow push-in on the 1978 photograph; the voice-over explains who Ah Ma was", "The line says what the picture already shows", "SCRIPT"),
            ("EP 2 · 28 to 34 s", "Polite talk about rent across the counter; the turn comes at second 40", "Thirty-seven seconds of setup with no new information", "STRUCTURE"),
            ("EP 3 · 0 to 4 s", "A 'Previously on' title card over a montage, music only", "A recap delays the hook", "STRUCTURE"),
            ("EP 3 · 43 to 49 s", "Darren tastes the kueh; loud music over the dialogue; captions missing", "The viewer cannot follow the line", "EDIT")],
      colw=[2.0, 5.0, 3.6, 1.5],
      src=_MOCK,
      x="To read a drop, find the beat that was on screen in those seconds. In Episode 1 viewers left while a voice-over explained a photograph they could already see: a scripting problem. "
        "In Episode 2 they left during a long stretch of setup before a late turn: a structural problem. Episode 3 opened on a recap card, another structural problem, and later lost viewers "
        "when music covered the dialogue and captions were missing: an editing problem."),
 dict(k="cards", t="Every Cause Is One of Three Kinds", s="Name the kind and you know who fixes it, and where.", cols=3,
      items=[("Structure", "A beat is late, missing or in the wrong place. Signs: an early cliff, or a long slide in the middle. Fix it in the beat sheet.", "route"),
             ("Script", "A line or scene does not earn its time. Signs: a step during dialogue or voice-over. Fix it by cutting lines.", "pen"),
             ("Edit", "Pace, sound, captions or a visible join. Signs: a step at a cut, or where sound and captions fail. Fix it on the timeline.", "film")],
      tip="'It was boring' is not a cause. Say what was on screen, and which of the three it was.",
      x="Every cause of a drop is one of three kinds. A structural cause is a beat that is late, missing or misplaced, and it is fixed in the beat sheet. A scripting cause is a line or scene "
        "that does not earn its time, fixed by cutting. An editing cause is pace, sound, captions or a visible join, fixed on the timeline. 'It was boring' is not a cause."),
 dict(k="table", t="From Finding to Change: Decide What Episode 4 Does Differently", s="A change is ready when an editor could carry it out without asking you a question.",
      head=["Kind", "Evidence", "Change for Episode 4", "How we will know"],
      body=[("STRUCTURE", "EP 2, 28 to 34 s: minus 11 points; EP 3, 0 to 4 s: a recap card", "Land the turn by second 25: reveal the buyer's name at second 22. Open on the hook, with no recap card", "Completion 41% or higher, the level of Episode 1; 65% or more still watching at second 3"),
            ("SCRIPT", "EP 1, 13 to 19 s: minus 11 points", "Cut every line that describes the picture; one line of 6 words over any still", "No 6-second window loses more than 6 points"),
            ("EDIT", "EP 3, 43 to 49 s: minus 9 points", "Music 15 dB under dialogue; every line captioned", "No spoken line loses more than 4 points")],
      colw=[1.6, 3.2, 4.6, 2.7],
      tip="One change of each kind, each tied to a number and a target. Then publish Episode 4 and read the curve again.",
      x="Turn each finding into a change that is specific enough for an editor to carry out, and give it a target. For structure: land the turn of Episode 4 by second 25 and open on the hook with no recap card. "
        "For script: cut every line that describes the picture. For the edit: keep music fifteen decibels under dialogue and caption every line. "
        "Each change names the metric that will show whether it worked."),
]

DEMO2 = [
 dict(k="loop", t="The Analysis Loop You Run After Every Episode", s="Your trainer completes one Change Plan row live, from the number to the target.",
      steps=[("chart", "Read", "Second 3, the last second, and the steepest drop after the opening."), ("search", "Match", "The beat on screen in those seconds."),
             ("lightbulb", "Name", "Structure, script or edit."), ("flag", "Decide", "One change an editor could carry out."), ("target", "Target", "The metric and the figure that will prove it.")],
      tip="python3 scripts/change_plan_check.py outputs/change-plan.csv → RESULT: CHANGE PLAN OK",
      x="Demonstration. The trainer completes one row of the Change Plan: read the number, match it to the beat on screen, name the kind of cause, decide one specific change and set a target metric. "
        "This loop is repeated after every episode."),
]

DEBRIEF = dict(k="cards", t="Lab 6 Debrief and Course Recap: One Change Each", s="Go round the room. Each learner states one change, its evidence and its target.", cols=3, dark=True,
      items=[("Your finding", "The episode, the seconds and the number.", "chart"),
             ("Your change", "What Episode 4 does differently, in one sentence.", "flag"),
             ("Your target", "The metric and the figure you will check.", "target")],
      x="Discussion. Each learner states one finding with its evidence, the change it leads to and the target that will show whether it worked. This closes the course content before the assessment.")

# ====================================================================== v2.0 additions (28 Nov 2026): covers, trailer, monetisation
def _after(lst, title, *specs):
    i = next(n for n, sp in enumerate(lst) if sp["t"] == title)
    lst[i + 1:i + 1] = list(specs)

POLL = ("Which Would Make You Pay for Episode 11?",
        ["A cliffhanger I cannot leave", "A character I need to see win", "A low price per episode", "Nothing: I only watch free"],
        "Every answer is a design decision: the cliffhanger, making us care, the price and the free teaser. Today's monetisation section covers all four.")


_after(A, "The Publishing Pack: Five Things Around the Video",
 dict(k="covers", t="Covers Win the Tap Before the Story Does",
      s="On a drama app, viewers choose from a grid of covers. Yours has a second to stand out.",
      points=[("image", "Two shapes", "A portrait cover for app grids (about 3:4; check the app's spec) and 9:16 for Shorts, Reels and TikTok."),
              ("bolt", "The loudest moment", "A face mid-reaction, the tin, the flame. Not a smiling group photo."),
              ("user", "Faces from the sheets", "Attach the character sheets of everyone on the cover, so they match the episode."),
              ("pen", "A title you can read small", "Big lettered title, high contrast, readable at thumbnail size."),
              ("layers", "Two extra versions", "Title only, and no title at all: the trailer ends on them.")],
      tip="Make three covers from three moments and test them. The one with the most taps becomes the series cover.",
      x="On drama apps, viewers choose what to watch from a grid of covers, so the cover is the first thing that has to work. Make a portrait cover for app grids, about 3:4 (check each app's own spec), and a 9:16 version "
        "for Shorts, Reels and TikTok. Show the loudest moment, attach the character sheets of everyone on it so the faces match the episode, and letter the title large enough to "
        "read at thumbnail size. Make a title-only and a no-title version as well, because the trailer ends on them."),
 dict(k="beats", t="A Trailer That Sells the Series in One Minute",
      s="A narrator line, then a real line from the episode, then the next narrator line. It ends on the poster.",
      segs=[("VO", 0, 7), ("LINE", 7, 12), ("VO", 12, 22), ("LINE", 22, 27), ("VO", 27, 39), ("LINE", 39, 45), ("VO", 45, 55), ("POSTER", 55, 60)], total=60,
      cards_=[("One narrator line per shot", "About ten short lines that tell the story up to the twist, never the ending."),
              ("Real lines between", "The narrator stops and a line from the episode plays: 'Don't trust Vivian…'"),
              ("Best moments only", "The hook, the turn and the cliffhanger of the first episodes, under the voice-over."),
              ("Flash into the poster", "A white flash, then a 5-second motion poster and one line: 'Watch the series.'")],
      tip="Write the trailer script with the micro_drama_cover_trailer skill: it returns the narrator lines and the shot under each one.",
      x="A trailer sells the whole series in about a minute. Write about ten short narrator lines, one for each shot, that tell the story up to the twist but never the ending. "
        "After most narrator lines, let a real line from the episode play. Put the best moments under the voice-over, add music, and end on a white flash into a five-second "
        "motion poster made from the no-title cover, with one call to watch the series."),
 dict(k="ladder", t="From Free Teaser to Paid Episodes: Five Ways a Series Earns",
      s="Grow the audience for free, then charge at the moment they cannot leave. Check each platform's current terms before you rely on it.",
      steps=[("megaphone", "Free teaser episodes", "Post the first episodes on TikTok, Shorts and Reels as a numbered playlist, each pointing to the next."),
             ("coins", "Platform payouts", "YouTube Partner Program: 1,000 subscribers and 10M Shorts views in 90 days for Shorts revenue share today."),
             ("lock", "Paywall at the cliffhanger", "TikTok Series: creators with 10,000+ followers sell collections of up to 80 videos at a price they set. Drama apps free 5 to 10 episodes, then charge coins or VIP."),
             ("users", "Memberships", "YouTube channel memberships (members-only Shorts must be original), or a creator subscription."),
             ("briefcase", "Brand series and licensing", "Crocs' series on ReelShort drew 7.8M views in three weeks. Sell or license a season to a drama app.")],
      src="YouTube Help: YouTube Partner Program; TikTok Newsroom, Series (2023); drama-app listings; WSJ on Crocs, 18 Mar 2026. Terms checked 24 Dec 2026",
      x="A series earns in stages. First, grow the audience for free with teaser episodes posted as a numbered playlist on TikTok, YouTube Shorts and Reels, each pointing to the next. "
        "Platform payouts come next: today YouTube's Partner Program opens Shorts revenue sharing at 1,000 subscribers and 10 million Shorts views in 90 days, with higher thresholds "
        "announced from 1 February 2027. Then put a paywall at the cliffhanger: TikTok Series lets creators with 10,000 or more followers sell collections of up to 80 videos at a "
        "price they choose, and drama apps give away the first 5 to 10 episodes before charging coins or a VIP subscription. Memberships and brand series follow: Crocs' series on "
        "ReelShort drew 7.8 million views in three weeks. Check each platform's current terms before you plan around them."),
 dict(k="table", t="A Money Plan for The Kueh Heiress", s="Free where people discover it, paid where they cannot stop. Every row is a plan, not a promise.",
      head=["Where", "Free", "Paid", "Rule that matters"],
      body=[("TikTok", "Episodes 1 to 3 in a playlist", "Episodes 4 to 6 as a TikTok Series collection", "10,000+ followers; AI label on"),
            ("YouTube Shorts", "All six, numbered", "Members-only behind-the-scenes and the recipe film", "Disclose realistic AI content"),
            ("A drama app", "Episodes 1 to 3", "Episodes 4 to 6 by coins or VIP", "No open upload: pitch or license the series to the app"),
            ("Ondeh Days", "—", "The commission fee for the series", "Brand rules: the shop is the setting, not the hero"),
            ("A second brand", "—", "A sponsored season two", "Show the storyboard before they pay for a shot")],
      colw=[2.0, 3.0, 4.0, 3.1],
      tip="Before a full season, post two or three versions of Episode 1's opening and keep the one that holds viewers past second 3.",
      x="A money plan matches each platform to what is free and what is paid. For The Kueh Heiress, the first three episodes stay free where people discover the series, the "
        "later episodes sit behind TikTok Series or a drama app's coins, YouTube members get extra material, and the brand pays for the commission. Before investing in a season, "
        "test two or three openings of Episode 1 and keep the one that holds viewers past the third second."))

QUIZ = [
 ("An episode has 15,000 views, 600 likes, 120 comments and 30 shares. What is its engagement rate?",
  ["0.5%", "4%", "5%", "50%"], 2,
  "(600 + 120 + 30) / 15,000 = 750 / 15,000 = 5%. Engagement counts likes, comments and shares against views."),
 ("What should a series cover show?",
  ["A smiling group photo of the cast", "The loudest moment, with a title you can read at thumbnail size", "The shop's logo", "A blank frame and the episode number"], 1,
  "Covers win the tap before the story does: a face mid-reaction or the key prop, faces matching the sheets, and a big lettered title."),
 ("Where does a paid series put its paywall?",
  ["Before Episode 1", "At a cliffhanger, after the free episodes have hooked the viewer", "In the middle of a scene", "Only after the finale"], 1,
  "Free episodes build the habit and the question. The paywall goes where the viewer most needs the answer."),
]

# v2.0 recap poll (house rule, v59 reference deck): a live survey question replaces the clickable MCQ; QUIZ stays as the trainer's recap notes and the LG self-check
RECAP = ('Where Will You Put the Paywall for Your Series?', ['After episode 3', 'After episode 5', 'After episode 10', 'No paywall: a brand pays'])

# ====================================================================== v3.0 (24 Dec 2026): genres, good practice, app demonstrations, prompt demos
import content_v3
content_v3.extend(6, globals())
