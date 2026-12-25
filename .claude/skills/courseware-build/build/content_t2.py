"""Topic 2 · Narrative Structure and Character (LO2). Same spec format as content_t1.py."""
import mock_data as M

_EP = M.EPISODES; _CH = M.CHARS

A = [
 dict(k="statement", big="A pretty clip gets one view.\nA question gets six.",
      small="Most AI micro dramas fail on story, not on technology: competent pictures, no arc, no character worth following, no reason to watch the next episode. "
            "This topic builds the part the tools cannot generate for you.", t="A pretty clip gets one view. A question gets six.",
      x="Most attempts at micro drama fail on story and not on technology. The pictures are competent, but there is no arc, no character worth following and no reason to watch "
        "the next episode. Narrative design is the work of building that reason: a premise, characters who want something, and an arc that ends every episode on an open question."),
 dict(k="cards", t="A Premise That Survives Six Episodes Has Four Parts", s="Test any idea against this sentence before you write a scene.", cols=4,
      items=[("When [event]", "Something happens that cannot be undone. 'Her grandmother dies.'", "bolt"),
             ("a [flawed lead]", "A person with a weakness the story will press on. 'A spreadsheet-minded analyst.'", "user"),
             ("must [goal] before [deadline]", "A visible goal and a clock. 'Recreate a lost recipe before the shophouse is sold in 30 days.'", "clock"),
             ("or [what is lost]", "The cost of failing, in personal terms. 'Lose the last thing her family built.'", "heart")],
      tip="The Kueh Heiress: " + M.LOGLINE,
      x="A premise that can sustain a series fits one sentence with four parts: an event that cannot be undone, a lead with a flaw, a visible goal with a deadline, and what is lost "
        "if the lead fails. If one part is missing, the series runs out of story. A premise without a deadline has no urgency; a premise without a flaw gives the lead nothing to overcome."),
 dict(k="table", t="Will It Last? Five Stress Tests for a Premise", s="A premise that fails two of these is a single video, not a series.",
      head=["Test", "Ask", "The Kueh Heiress"],
      body=[("The question test", "What single question keeps a viewer until the last episode?", "Will Mei Lin recover the recipe before the shop is sold?"),
            ("The obstacle test", "Can you name five different things that go wrong?", "Missing card, rival's offer, failed batch, betrayal, the flame"),
            ("The opponent test", "Does someone want the opposite, and believe they are right?", "Vivian believes the recipe was promised to her"),
            ("The clock test", "What makes waiting impossible?", "The shophouse sells in 30 days, then in 3 days"),
            ("The production test", "Can it be told with three characters and two locations?", "Mei Lin, Vivian, Darren; the shop and the five-foot way")],
      colw=[2.3, 4.9, 4.9],
      x="Stress-test a premise with five questions. What one question holds the viewer to the end? Can you list five different setbacks? Is there an opponent who believes they are right? "
        "Is there a clock? And can you produce it with three speaking characters and two locations? The last test matters most with AI tools, because every extra face and place multiplies the work of keeping things consistent."),
 dict(k="timeline", t="One Arc Across the Series: Stakes Climb Every Episode",
      s="Six episodes of The Kueh Heiress. Each circle is the stakes level; none is lower than the one before.",
      nodes=[(f"EP {n} · {t}", str(s), q) for n, t, h, tu, c, s, q in _EP], dark=True,
      tip="The series question is asked in Episode 1 and answered in Episode 6. Everything between makes the answer harder.",
      x="A series arc is one story stretched across all the episodes. The series question is asked in Episode 1 and answered in the last episode. In between, the stakes rise step by step "
        "and never fall: each episode makes the answer harder to reach. In The Kueh Heiress the stakes climb from a missing card to a burning one."),
 dict(k="compare", t="Two Arcs Run at Once: the Series and the Episode", s="Every episode is a small story inside the large one.",
      left=("Series arc (six episodes)", "route", ["One question, asked once, answered at the end", "The lead's flaw is tested, causes a setback, then is overcome",
                                                   "Stakes rise from episode to episode", "Ends in a resolution that pays off Episode 1"]),
      right=("Episode arc (60 seconds)", "clock", ["One smaller question, opened by the hook", "A turn changes what the lead wants right now",
                                                   "Stakes rise within the minute", "Ends on a new question, never on rest"]),
      tip="Check both: can you say in one line what changed in this episode, and what it changed for the series?",
      x="Two arcs run together. The series arc asks one large question and answers it at the end. The episode arc is a complete small story of a minute: a hook, a turn and an ending. "
        "The difference is the ending. A series ends in a resolution. An episode ends on a new question."),
]

DISCUSS = dict(k="cards", t="Three Loglines. Which One Runs Out by Episode 2?", s="In threes: pick the one you would commission, and say which stress test the others fail.", cols=3,
      items=[("A", "A young woman takes over her grandmother's kueh shop and learns to love baking.", "question"),
             ("B", "When her grandmother dies, an analyst must recreate a lost recipe before the shophouse is sold in 30 days.", "question"),
             ("C", "A magical kueh grants one wish to whoever eats it, and everyone in Joo Chiat wants it.", "question")],
      tip="Logline A has no clock and no opponent. Logline C needs a new character every episode. What would you change to save each?",
      x="Discussion. Three loglines for the same shop. Decide which would survive six episodes and which test the others fail: the question, the obstacle, the opponent, the clock or the production test.")

DEMO1 = [
 dict(k="flow", t="From Brief to Bible with an AI Writers' Room", s="Your trainer builds the series bible live. The assistant pitches; the trainer chooses and rewrites.",
      steps=[("file", "Paste the brief", "The Ondeh Days brief goes in whole, brand rules included."),
             ("chat", "Ask for five premises", "A title, a logline in the four-part form, and the series question."),
             ("target", "Choose and rewrite", "The trainer rejects four, and rewrites the fifth in plain words."),
             ("users", "Draft three characters", "Want, obstacle, flaw, look and first line."),
             ("route", "Build six arc rows", "Hook, turn, cliffhanger, stakes and the open question.")],
      tip="Watch what the trainer refuses: generic names, a lead with no flaw, and any premise where the shop is the hero.",
      x="Demonstration. The trainer pastes the brief into an AI assistant, asks for five premises, rejects four, and rewrites the chosen logline. "
        "Then the assistant drafts three characters and six arc rows, and the trainer corrects each. Notice that the choices are the trainer's: the assistant supplies options and volume."),
]

B = [
 dict(k="table", t="Character in Three Lines: Want, Obstacle, Flaw", s="You have seconds, not scenes. Each character needs three facts and one look.",
      head=["Character", "Wants", "Blocked by", "Flaw", "Recognised in one second by"],
      body=[(n, w, o, f.split(":")[0], lk.split(", ", 1)[1]) for r, n, w, o, f, lk, fl in _CH],
      colw=[1.6, 2.5, 3.0, 2.0, 3.0],
      tip="Want is what the camera can show them chasing. Flaw is what must change by the last episode. The look feeds your character sheet in Lab 3.",
      x="A micro drama character is built from three facts. The want is what we see them chase. The obstacle is what blocks them. The flaw is the weakness the story presses on, "
        "and for the lead it must cause a setback before it is overcome. Add a look that identifies the character in one second: hair, clothes and one signature prop. "
        "That look is what you will give the image model in Lab 3."),
 dict(k="rows", t="Conflict Needs an Opponent Who Is Right", dark=True,
      s="Stakes rise when both sides have a case. A villain who is simply bad gives you one episode.",
      items=[("scale", "Give the opponent a fair claim", "Vivian was Ah Ma's apprentice for nine years. She believes the recipe was promised to her."),
             ("trend", "Raise the cost, not the volume", "From losing a recipe, to losing the shop, to losing the only complete copy. Each step costs more."),
             ("user", "Make the flaw cause a setback", "In Episode 3 Mei Lin refuses help and bakes alone. The queue walks away. Her flaw did that, not bad luck."),
             ("handshake", "Keep one loyalty unclear", "Darren serves the sale and loves the shop. Viewers return to find out which wins.")],
      x="Conflict is two people wanting things that cannot both happen. It lasts longer when the opponent has a fair claim. Escalation means the cost of failing rises at each step: "
        "raise what is at risk, not how loudly people argue. Let the lead's flaw cause at least one setback, so the story is about a person changing and not about luck."),
 dict(k="beats", t="Hook, Turn, Cliffhanger: the Three Moments You Construct",
      s="Episode 1 of The Kueh Heiress. Everything else in the minute exists to connect these three.",
      segs=[("HOOK", 0, 3), ("", 3, 20), ("TURN", 20, 34), ("", 34, 52), ("CLIFFHANGER", 52, 60)], total=60,
      cards_=[("Hook: an image that asks", _EP[0][2] + "."), ("The turn: new information", _EP[0][3] + "."), ("Cliffhanger: a question, cut", _EP[0][4] + ".")],
      tip="Write these three first. If any one is weak, no amount of polish on the rest will hold the viewer.",
      x="Construct three moments in every episode. The hook is an image that asks a question in the first three seconds. The turn is new information that changes what the lead wants. "
        "The cliffhanger cuts on an open question. In Episode 1 the hook is the gap in the recipe cards, the turn is the sale notice, and the cliffhanger is a voice note that is cut off."),
 dict(k="table", t="Four Honest Cliffhangers and Three That Cheat", s="A cliffhanger is a promise. Break it and viewers stop believing the next one.",
      head=["Type", "The move", "In The Kueh Heiress"],
      body=[("Revelation", "We learn something that changes the past", "The old photo: the card was torn in half (EP 2)"),
            ("Arrival", "Someone or something enters at the worst time", "The sale notice has a new date: 3 days (EP 4)"),
            ("Choice", "A character must decide, and we cut before they do", "Vivian holds her half over the flame (EP 5)"),
            ("Reversal", "An ally or a fact turns out to be the opposite", "'This isn't hers. I ate hers for ten years.' (EP 3)"),
            ("Cheat: the fake-out", "It was a dream, a prank or nothing", "Never. The viewer feels robbed."),
            ("Cheat: the repeat", "The same type three episodes running", "Vary the type from episode to episode."),
            ("Cheat: the quick answer", "The next episode resolves it in its first second", "Let the answer cost something.")],
      colw=[2.4, 4.8, 4.9],
      x="Four kinds of cliffhanger keep their promise: a revelation, an arrival, a choice and a reversal. Three kinds cheat: the fake-out that turns out to be a dream or a prank, "
        "the same type repeated episode after episode, and the question answered in the first second of the next episode. A cheated viewer does not trust the next cliffhanger."),
]

DEMO2 = [
 dict(k="table", t="One Weak Cliffhanger, Rewritten Three Ways", s="Your trainer takes a flat ending for Episode 2 and rebuilds it, then runs arc_check.py on the whole arc.",
      head=["Version", "The last image or line", "Verdict"],
      body=[("Weak", "Vivian leaves the shop and Mei Lin looks worried.", "No question. Nothing to come back for."),
            ("Revelation", "Vivian shows an old photo: Ah Ma holds a recipe card torn in half.", "Who has the other half?"),
            ("Choice", "Vivian slides the cash closer: 'Decide by tonight.' Mei Lin's hand moves towards it.", "Will she sell?"),
            ("Reversal", "Vivian recites the recipe, then says: 'I wrote that card.'", "Whose recipe is it?")],
      colw=[1.8, 6.6, 3.7],
      tip="python3 scripts/arc_check.py outputs/series-bible.csv → RESULT: ARC OK. The script checks structure. Only you can judge whether the question is worth a tap.",
      x="Demonstration. The trainer takes a weak ending, in which a character simply looks worried, and rewrites it as a revelation, a choice and a reversal. Each version leaves a different question. "
        "The trainer then runs arc_check.py, which confirms six episodes, rising stakes and no fake-outs. The script checks structure; you judge the quality."),
]

DEBRIEF = dict(k="cards", t="Lab 2 Debrief: Does the Cliffhanger Pull or Frustrate?", s="Two volunteers read their six cliffhangers aloud. The class votes after each one.", cols=3, dark=True,
      items=[("Would you tap next?", "Thumbs up or down after each cliffhanger, at once, without discussion.", "thumbs"),
             ("Where did you feel cheated?", "Name the episode. Was it a fake-out, a repeat or a quick answer?", "alert"),
             ("What did the writer change by hand?", "Each volunteer shows one line the assistant wrote and the line that replaced it.", "pen")],
      x="Discussion. Two learners read their six cliffhangers aloud and the class votes on each. Identify any ending that frustrates, and hear which lines each writer rewrote by hand.")

# ====================================================================== v2.0 additions (28 Nov 2026): the four moves, tropes, five rules, chained episodes
def _after(lst, title, *specs):
    i = next(n for n, sp in enumerate(lst) if sp["t"] == title)
    lst[i + 1:i + 1] = list(specs)

POLL = ("Which Moment Made You Press 'Next Episode' Last Time?",
        ["A shock in the first seconds", "A character I wanted to win", "A secret the viewer knew and they didn't", "An ending that stopped mid-moment"],
        "Each answer is one of today's moves: the hook, making us care, the viewer knowing more, and the cliffhanger. Ask two people to describe the moment.")

QUOTE = ("Show the viewer the danger the character cannot see. A surprise lasts seconds; suspense lasts the whole episode.",
         None, "After Hitchcock's 'bomb under the table': the viewer who knows more keeps watching.")

_after(A, "Two Arcs Run at Once: the Series and the Episode",
 dict(k="beats", t="Every Episode Runs on Four Moves: Hook, Build-up, Escalation, Cliffhanger",
      s="A 75-second episode, the longest The Kueh Heiress allows. The four moves repeat in every episode of the season.",
      segs=[("HOOK", 0, 5), ("BUILD-UP", 5, 35), ("ESCALATION", 35, 64), ("CLIFF", 64, 75)], total=75,
      cards_=[("Hook: open on the loudest moment", "Show the peak first, without the reason. A dented tin, a gap where one card should be."),
              ("Build-up: swing the emotion", "Every 20 to 30 seconds: a start, then hope, then a hit, then a chance."),
              ("Escalation: something unexpected", "A new person, new information, a higher cost. Darren arrives with the sale notice."),
              ("Cliffhanger: stop one moment early", "End on a face, just before the answer. Ah Ma's voice note cuts off.")],
      tip="Check each move with one question: would a stranger who saw only this move want the next one?",
      x="Every episode is built on four moves. The hook opens on the loudest moment of the story, before the viewer knows how it got there. The build-up gives the context, "
        "and swings the emotion every 20 to 30 seconds: a starting point, then hope, then a hit, then a chance. The escalation brings something the viewer did not see coming: "
        "a new character, new information or a higher cost. The cliffhanger stops one moment too early, usually on a face, just before the answer."),
 dict(k="cards", t="Tropes Viewers Already Love, Pointed at The Kueh Heiress",
      s="Start from a situation people understand in one second. Then make it yours.", cols=3,
      items=[("The unexpected chance", "Someone overlooked is suddenly seen. Mei Lin, the analyst who cannot bake, inherits the shop.", "star"),
             ("The inheritance", "A will, a promise or a recipe decides who gets everything. Whose recipe is it?", "file"),
             ("The secret identity", "Someone is not who they seem. Is Darren on Mei Lin's side or the buyer's?", "eye"),
             ("Revenge and justice", "The humiliated get even. Vivian believes she was cheated of the recipe.", "scale"),
             ("Rivalry", "Two people want the one thing only one can have. Mei Lin and Vivian, one card.", "target"),
             ("Love against the odds", "Two people want to be together and something stands in the way. Use it as a side plot.", "heart")],
      tip="Browse the drama app's categories before you write: revenge, secret identity and second chance tell you what viewers are paying for this month.",
      x="Short dramas build on situations audiences recognise at once. Common starting points are the unexpected chance, in which an ordinary person suddenly gets an opportunity; "
        "the inheritance or will; the secret identity; revenge; rivalry; and love against the odds. A trope is a starting point, not a script: The Kueh Heiress combines the unexpected "
        "chance, the inheritance and a rivalry, and makes them specific with a Joo Chiat shop, a tin of cards and a thirty-day clock."),
 dict(k="video", t="How a Viral Short Drama Builds Its Four Moves", url="https://youtu.be/cBxKZcalwkM",
      s="An accountant trips into a fashion casting and becomes its new face. Each scene is judged against its job in the story before anything is remade.",
      points=[("The hook is a peek", "The episode opens on its loudest moment without the reason, so the viewer stays to find out."),
              ("Swings every 20 to 30 seconds", "A starting point, then hope, then another hit, then a chance."),
              ("Escalation is the secret", "New characters show up and the conflict grows in a way the viewer does not expect."),
              ("End just before the answer", "Someone is about to decide, reveal who they are or walk out changed. Cut.")],
      tip="Before you generate a scene, name its job: hook, build-up, escalation or cliffhanger. A scene with no job gets cut.",
      src="Higgsfield AI, 'How We Made an AI Short Drama That Looks Like a Real Movie', YouTube, 22 Oct 2026",
      x="A short drama about an accountant who trips into a casting and is chosen as the face of a fashion house shows the four moves at work. The hook is a peek at the loudest "
        "moment. The context swings the emotion every 20 to 30 seconds. The escalation brings new characters and a turn the viewer does not expect. The cliffhanger ends just before "
        "the answer: someone is about to decide, reveal who they are or walk out changed. Each scene is judged against its job in the story before anything is regenerated."))

_after(B, "Conflict Needs an Opponent Who Is Right",
 dict(k="table", t="Five Story Rules Every Episode Must Pass", s="Check the script against all five before you plan a single shot.",
      head=["Rule", "What it means", "The Kueh Heiress, Episode 1"],
      body=[("1  Question first", "Open on a moment that makes people ask why, and hold back the answer", "A tin of recipe cards with one gap. Why is one missing?"),
            ("2  Make us care", "Early on, the lead does something fair and is treated badly for it", "Mei Lin stays to save Ah Ma's shop; Darren hands her a sale notice"),
            ("3  The viewer knows more", "Show a danger the character cannot see", "We hear 'Don't trust Vivian'; Mei Lin has just let Vivian in"),
            ("4  Every beat turns", "Each moment changes things; link beats with 'but' or 'therefore', never 'and then'", "She finds the tin, BUT a card is missing, THEREFORE she must bake from memory"),
            ("5  Payoff, then reopen", "Give a small win, then open a bigger question and stop", "She finds half a card; it is torn, and someone has the other half")],
      colw=[2.3, 4.6, 5.2],
      tip="Ask your AI assistant to check the script against these five rules and show a table, rule by rule. Fix only the rules that fail.",
      x="Five rules explain why viewers keep watching. Question first: open on a moment that makes people ask why and hold back the answer. Make us care: show the lead doing "
        "something kind or fair and being treated badly for it, because we only worry about people we like. The viewer knows more: show a danger the character cannot see. "
        "Every beat turns: each moment changes the situation and links to the last with 'but' or 'therefore', never 'and then'. Payoff, then reopen: give the viewer the win "
        "they were hoping for, then open a bigger question and stop. That stopping point is where paid apps put the paywall."),
 dict(k="rows", t="Build-up: Swing the Emotion Every 20 to 30 Seconds", dark=True,
      s="Flat context loses the viewer. Each swing is a small turn in the lead's fortune.",
      items=[("flag", "Start: where she stands", "Mei Lin, office shirt, alone in Ah Ma's shop after the funeral. Low."),
             ("lightbulb", "Hope: something to hold", "The tin of recipe cards: she can rebuild the ondeh-ondeh. Up."),
             ("bolt", "Hit: it is taken away", "One card is missing, and Darren brings the sale notice: 30 days. Down."),
             ("rocket", "Chance: a door opens", "Ah Ma's voice note starts playing. Up, and then it cuts off.")],
      x="The context section of an episode is where most viewers drift away, because it explains instead of moving. Keep it moving with an emotional swing every 20 to 30 seconds: "
        "a starting point, then hope, then a hit, then a chance. Each swing is a small change in the lead's fortune that the viewer can feel without being told."),
 dict(k="chain", t="Escalation Carries Over: Every Cliffhanger Is the Next Hook",
      s="The last image of one episode becomes the first image of the next. The viewer never lands.",
      eps=[(f"Episode {e[0]} · {e[1]}", e[2].rstrip(".") + ".", e[4] if e[4][-1] in ".'!?" else e[4] + ".") for e in _EP[:3]],
      tip="Stakes climb from episode to episode and never fall. If an episode opens calmer than the last one ended, rewrite its first five seconds.",
      x="Escalation does not stop at the end of an episode. Each cliffhanger becomes the next episode's hook, and the stakes rise from one episode to the next. "
        "In The Kueh Heiress, the voice note that cuts off at the end of Episode 1 leads straight to Vivian's offer in Episode 2, and the torn card at the end of Episode 2 "
        "is what Mei Lin finds in Episode 3. A viewer who arrives at any episode lands in the middle of a question."))

_after(B, "Four Honest Cliffhangers and Three That Cheat",
 dict(k="cards", t="Characters the Camera Can Tell Apart in One Second",
      s="AI video forgets faces. Design each character so a detail and a voice carry them.", cols=3,
      items=[("One detail nobody else has", "Mei Lin's thin silver watch. Vivian's jade bangle. Darren's lanyard and property folder.", "star"),
             ("A voice card", "Mei Lin: quick, flat, clipped. Vivian: low, slow, every word placed. The voice tells us who is good.", "chat"),
             ("The same words every time", "Write the look once and paste it into every prompt, word for word. Change nothing between scenes.", "file")],
      tip="The voice card stays the same in every scene; only the emotion is pushed up or down. The look feeds your character sheet in Lab 3.",
      x="A viewer must recognise each character in one second, and an AI video model needs help to keep them the same. Give every character one signature detail that nobody else "
        "in the story has, and a voice card: a short description of how they sound, which also tells the viewer who is good and who is not. Write both once and reuse them word "
        "for word in every prompt, changing only the emotion for the scene."))

QUIZ = [
 ("What should the first five seconds of an episode show?",
  ["A recap of the last episode", "The shop's logo and the series title", "The loudest moment, before the viewer knows how we got there", "The characters introducing themselves"], 2,
  "Open on the peak and hold back the reason. The question 'how did we get here?' keeps the viewer watching the build-up."),
 ("Which link between two beats keeps the story moving?",
  ["'And then'", "'But' or 'therefore'", "'Meanwhile'", "'Later that day'"], 1,
  "'But' and 'therefore' mean each beat changes the situation or causes the next. 'And then' lists events and lets the viewer drift."),
 ("Which ending is an honest cliffhanger?",
  ["It was all a dream", "Vivian holds the card over the flame, and we cut before she decides", "The next episode answers it in its first second", "The same arrival as the last two episodes"], 1,
  "A choice cut before it is made keeps its promise. A dream, a quick answer or a repeated type cheats the viewer, who then stops trusting the next one."),
]

# v2.0 recap poll (house rule, v59 reference deck): a live survey question replaces the clickable MCQ; QUIZ stays as the trainer's recap notes and the LG self-check
RECAP = ('Which of the Four Moves Is Weakest in Your Episode 1?', ['The hook', 'The build-up', 'The escalation', 'The cliffhanger'])

# ====================================================================== v3.0 (24 Dec 2026): genres, good practice, app demonstrations, prompt demos
import content_v3
content_v3.extend(2, globals())
