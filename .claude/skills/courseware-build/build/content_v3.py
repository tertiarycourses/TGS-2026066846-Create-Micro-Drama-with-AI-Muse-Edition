"""Version 3 layer, shared word for word by the three editions (Higgsfield, Muse, ChatGPT), 24 Dec 2026.

Adds to every topic: the genres in detail, good practice for episodes, scenes, storyboards, shots, prompts and the edit,
the LahLah Drama and LahLah Video demonstrations, and one PROMPT DEMO per topic that leads into the learner's own-prompt
challenge in the lab. The demonstrations use The Last Cup (the finished sample inside LahLah Drama); learners do the
challenge on The Kueh Heiress. What differs between editions comes from tool_v3.TOOL only.

Each content_tN.py ends with:  import content_v3; content_v3.extend(N, globals())"""
from tool_v3 import TOOL as T

APP = "LahLah Drama, a free course app by Tertiary Infotech Academy. Screen captured 24 Dec 2026."
VID = "LahLah Video, the free course editor by Tertiary Infotech Academy. Screen captured 24 Dec 2026."
CUP = "The Last Cup, the sample series inside LahLah Drama. Pictures drawn with AI; every person is fictional."
JUDGE = "Course guidance from Tertiary Infotech Academy, 24 Dec 2026. Tools change; test one shot before you commit a genre."

def _after(lst, title, *specs):
    i = next(n for n, sp in enumerate(lst) if sp["t"] == title); lst[i + 1:i + 1] = list(specs)
def _before(lst, title, *specs):
    i = next(n for n, sp in enumerate(lst) if sp["t"] == title); lst[i:i] = list(specs)

# ====================================================================== TOPIC 1: the format and its genres
def _t1(A, B, DEMO1, DEMO2):
    _after(A, "Where You Meet Micro Drama Today",
     dict(k="table", t="What Viewers Stream Most: Love, Then Betrayal, Then Revenge", s="Themes ranked by streams on 15 English-language micro drama channels on YouTube, first half of 2026.",
          head=["Rank", "Theme", "Streams", "What it tells a writer"],
          body=[("1", "Romance", "10.3 million", "The biggest audience and the most competition. You need a fresh place or job."),
                ("2", "Betrayal", "8.4 million", "Works inside any genre: a partner, a sister, a business friend."),
                ("3", "Revenge", "7.2 million", "Gives the lead a goal in one line, so it suits short episodes."),
                ("6", "Deception", "5.2 million", "Secrets are cheap to film: a face, a letter, a phone."),
                ("7", "Billionaire", "5.0 million", "Status is shown by clothes and rooms, so it reads in one second."),
                ("10", "Forbidden love", "2.4 million", "A ready-made obstacle: family, rank or rules.")],
          colw=[0.9, 2.2, 1.9, 7.1],
          tip="One episode can carry several themes. The Kueh Heiress uses betrayal and deception inside a family story.",
          src="Digital i, 9 Dec 2026: H1 2026, 15 English-language YouTube channels, 17 markets. Ranks 4, 5, 8 and 9 are left out here.",
          x="Research by Digital i ranked the themes viewers streamed on fifteen English-language micro drama channels on YouTube in the first half of 2026, across seventeen markets. Romance came first with "
            "10.3 million streams, then betrayal with 8.4 million and revenge with 7.2 million. Deception, billionaires and forbidden love also made the top ten. In that sample women accounted for 73.7% of viewing "
            "time. Forrester's survey, published on 3 September 2026, adds a warning against stereotypes: men were as likely as women to have watched, and viewers also choose comedy, crime, "
            "thriller, fantasy and horror. Use the ranking to know the competition, then choose the genre your story needs."),
     dict(k="table", t="Genres of the Heart: Six Stories About People You Love", s="A genre is a promise. It tells the viewer which feeling they will get, and how soon.",
          head=["Genre", "Viewers come for", "Opens on", "Ends an episode on", "Avoid"],
          body=[("Romance", "The near miss: will they, won't they", "Two strangers forced together: one lift, one contract", "A hand pulled away; a third person at the door", "Love at first sight with no obstacle"),
                ("Betrayal and revenge", "Seeing a wrong paid back", "The betrayal itself, seen by the lead", "The enemy smiles: they were expecting this", "A lead who only suffers and never acts"),
                ("Family and inheritance", "Old secrets, divided loyalty", "An object left behind: a will, a tin, a key", "A second document, a missing page", "Six relatives nobody can tell apart"),
                ("Hidden identity", "Knowing more than the bully does", "The powerful one treated as nobody", "The chair turns; the name is read out", "Revealing it in Episode 1 with nothing left"),
                ("Second chance", "Regret, and one more try", "The ex is the new boss, doctor or tenant", "A message that was never sent is found", "Flashbacks longer than the present"),
                ("Healing and home", "Warmth, food, small kindness", "Someone returns to a place they left", "A quiet loss: the shop light goes off", "No stakes. Even gentle stories need a deadline")],
          colw=[1.8, 2.5, 2.9, 2.7, 2.2],
          tip="The Kueh Heiress is family and inheritance. The Last Cup is hidden identity.",
          src=JUDGE,
          x="A genre is a promise about feeling. Romance sells the near miss: two people are pushed together and something keeps them apart, so every episode ends on an interruption. "
            "Betrayal and revenge sells justice: we see the wrong first, then watch the lead plan, and the lead must act in every episode or viewers lose patience. "
            "Family and inheritance sells secrets: one object left behind starts the story, and each episode adds a document, a witness or a missing page. Keep the cast to three or four people. "
            "Hidden identity sells the pleasure of knowing more than the bully: the viewer waits for the moment the room finds out, so hold the reveal back or give it a new problem. "
            "Second chance sells regret: the past walks back in with power over the present. Keep the flashbacks shorter than the scene they interrupt. "
            "Healing stories sell warmth and food and a place to belong. They still need a deadline or something to lose, or there is no reason to press next."),
     dict(k="table", t="Genres of the World: Six Stories About Power, Danger and Luck", s="The same four moves run underneath. What changes is the kind of question you leave open.",
          head=["Genre", "Viewers come for", "Opens on", "Ends an episode on", "Avoid"],
          body=[("Underdog rise", "Someone small beating someone big", "The public put-down", "The next, bigger test is announced", "Winning every round: let them lose one"),
                ("Mystery and thriller", "Working it out before the lead does", "The body, the blood, the empty bed", "A clue that points at a friend", "Clues the viewer was never shown"),
                ("Horror", "Dread, then the jolt", "A normal room with one wrong detail", "The thing is behind them; cut", "Showing the monster too soon"),
                ("Fantasy and rebirth", "A second life, a power, a rule to break", "The death or the wish that starts it", "The power's price is named", "Rules that change when the plot needs it"),
                ("Workplace and comedy", "Seeing your own boss up there", "A small lie told to look good", "The lie needs a bigger lie", "Jokes that need a long set-up"),
                ("Period and action", "Costume, honour, the fight", "A blade, a gate, an order", "A weapon drawn, not yet used", "Crowds and contact fights in AI video")],
          colw=[1.8, 2.5, 2.9, 2.7, 2.2],
          tip="Pick the feeling first, then the genre that delivers it fastest.",
          src=JUDGE,
          x="These six genres turn on power, danger and luck. The underdog rise sells a small person beating a big one: open on the public put-down, raise the size of each test, and let the lead lose one round. "
            "Mystery and thriller sells the chance to solve it first: every clue must be on screen before it matters, and the best cliffhanger points at someone we trust. "
            "Horror sells dread: an ordinary room with one wrong detail, long silences, and a cut before we see the threat. "
            "Fantasy and rebirth sells a second life or a power: state the rule and its price early and never change it. "
            "Workplace and comedy sells recognition: a small lie grows bigger each episode, and each joke lands in one shot. "
            "Period and action sells costume and honour: a weapon drawn is a stronger ending than a long fight, and it is far easier to generate."),
     dict(k="table", t="One Tin, Four Genres: the Same Opening Told Four Ways", s="Mei Lin opens a biscuit tin and one recipe card is missing. The prop never changes. The promise does.",
          head=["Told as", "First frame", "First line", "Question left open", "Light and sound"],
          body=[("Family secret", "Her fingers stop at the gap in the cards", "'Ah Ma left me forty-one recipes.'", "Who took the missing one?", "One warm bulb; a clock"),
                ("Romance", "Two hands reach for the same tin", "'That's mine.' 'It has my name in it.'", "Why is his name in her tin?", "Soft window light; rain"),
                ("Horror", "The gap is there. Then the card is back", "'I counted these last night.'", "Who else is in the shop?", "Teal shadows; the lid ticks"),
                ("Comedy", "She photographs the gap for her boss", "'It's fine. Nobody eats ondeh-ondeh.'", "Who is behind her? The queue", "Bright daylight; a door bell")],
          colw=[1.5, 3.1, 3.0, 2.5, 2.0],
          tip="Lab 1's challenge asks you to do this with your own prompt.",
          x="One prop can open four different series. Told as a family secret, her fingers stop at the gap and we ask who took the card. Told as romance, two hands reach for the tin and his name is inside it. "
            "Told as horror, the card that was missing is back. Told as comedy, she says nobody eats ondeh-ondeh and the queue is standing behind her. The first frame, the first line, the light and the sound "
            "change together, because each genre promises a different feeling. In your lab challenge you will write a prompt that does this for the opening of your own series."),
     dict(k="table", t="Genre Decides What You Must Film", s="Choose with your tools in mind. Some genres are kinder to AI video than others.",
          head=["Genre", "Easier with AI video", "Harder with AI video", "A way round it"],
          body=[("Family, mystery", "Faces, hands, objects, one room", "Long talk between two people", "Two single shots, one person in each"),
                ("Hidden identity", "Clothes, rooms, a look across a table", "The same face in ten outfits", "One outfit each; a small change at the reveal"),
                ("Romance", "Glances, near misses, rain on glass", "Kissing, hugging, holding hands", "Cut away: a door closing, two cups"),
                ("Horror, fantasy", "Dark rooms, impossible places", "One creature that looks the same twice", "Show its shadow, its sound, its effect"),
                ("Comedy", "One strong reaction shot", "Timing between two actors", "Let the edit make the pause"),
                ("Period, action", "Costume, landscape, a drawn blade", "Contact fights, crowds, horses", "The moment before and the moment after")],
          colw=[2.0, 3.4, 3.4, 3.3],
          tip="Low budget? One room, three faces, one object. Family, mystery and hidden identity all fit.",
          src=JUDGE,
          x="Every genre asks for certain shots, and AI video makes some shots more easily than others. Faces, hands, objects and moody single rooms are its strengths, so family stories, mysteries and hidden identity "
            "stories are kind to a small team. Touch between two people, crowds and contact fights are its weak points. That does not rule out romance or action. It means you film the look before the kiss and "
            "the cups after it, or the blade being drawn and the hat on the ground. Choose your genre with your shot list in mind."))
    DEMO1.append(
     dict(k="shot", t="LahLah Drama: a Whole Series in One Window", path="dr-home.png",
          s="Your trainer opens The Last Cup, a finished sample. Everything you will make over two days has a place here.",
          steps=[("Pick the series, top left", "The Last Cup is finished. The Kueh Heiress is yours to work on."),
                 ("Work down the left side", "Episodes, Storyboard, Character Sets, Scripts, Shots, Prompts."),
                 ("Read the PASS and FIX labels", "The app checks your plan against this course's rules as you save."),
                 ("Watch the strip at the bottom", "Every shot of the open episode, in order, with its length.")],
          label="LahLah Drama · The Last Cup, six episodes", src=APP,
          x="Demonstration. LahLah Drama holds a whole series in one window. The left side follows the order of the work: episodes, storyboard, character sets, scripts, shots and prompts. "
            "The strip along the bottom shows every shot of the open episode. The app checks each page against the rules of this course and shows PASS or what to fix. The Last Cup is a finished six-episode sample "
            "you can learn from; The Kueh Heiress is the series you will build. You do not need an AI account to use the app: choose the writer called Practice (no AI) and bring in your own files."))
    DEMO2.append(
     dict(k="prompt", t="Prompt Demo: One Object, Two Genres", s="Your trainer writes this one live. Then it is your turn in Lab 1.",
          text="You are the head writer of a vertical micro drama studio.\n"
               "OBJECT: a staff coffee trolley. PLACE: the lobby of a large company.\n\n"
               "Write the first 10 seconds of Episode 1 in TWO genres: hidden identity, then comedy.\n"
               "For each one give:\n"
               "FIRST FRAME: what we see at second 0.\n"
               "FIRST LINE: 8 words or fewer.\n"
               "OPEN QUESTION: what the viewer now has to know.\n"
               "LIGHT AND SOUND: one line.\n\n"
               "RULES: the same two people in both. No real companies. Nobody explains.\n"
               "Finish with one sentence: which version makes us wait longer, and why?",
          side=[("target", "Why it works", "A role, a fixed object, named parts and a limit on every line."), ("eyecheck", "Judge it", "Cover the first line. Does the frame alone raise a question?"),
                ("edit", "Then change one thing", "Swap one genre. Keep everything else.")], label="PROMPT DEMO  ·  the trainer's prompt for The Last Cup",
          x="Demonstration. The trainer writes a prompt that asks for the same opening in two genres. The object, the place and the people stay fixed, so only the genre changes and the class can compare fairly. "
            "The prompt names the parts it wants back and sets a limit on each, which keeps the answer short enough to judge."))

# ====================================================================== TOPIC 2: the season and the episode
def _t2(A, B, DEMO1, DEMO2):
    _after(A, "Tropes Viewers Already Love, Pointed at The Kueh Heiress",
     dict(k="flow", t="Choose One Main Genre, Then Add One Spice", s="Two genres give you surprise. Three give you confusion. Decide in this order.",
          steps=[("heart", "Name the feeling", "What should a viewer feel at second 60? Longing, dread, justice?"), ("target", "Pick the main genre", "The one that delivers that feeling in Episode 1."),
                 ("star", "Add one spice", "A second genre for the turns: a family story with a mystery inside."), ("camera", "Check you can film it", "One room, three faces, one object?"),
                 ("eye", "Test the first frame", "Show it with no words. Can a stranger name the genre?")],
          tip="The Kueh Heiress: family secret first, mystery as the spice. The Last Cup: hidden identity first, workplace as the spice.",
          x="Choose a genre in five steps. Name the feeling you want at the end of the episode. Pick the main genre that delivers it fastest. Add one second genre as a spice, used for the turns. "
            "Check that you can film it with your tools and your cast. Then test the first frame on someone who knows nothing: if they can name the genre without a word of dialogue, the promise is clear."))
    _after(A, "One Arc Across the Series: Stakes Climb Every Episode",
     dict(k="table", t="What Each of the Six Episodes Is For", s="Every episode has a job. Compare the two course series, row by row.",
          head=["Episode", "Its job", "The Last Cup", "The Kueh Heiress"],
          body=[("1", "Ask the series question", "Rachel insults the coffee lady, who runs the company", "One recipe card is missing and the shop will be sold"),
                ("2", "Make it cost something", "The test: win back a lost customer. It is her mother's stall", "Vivian offers cash and already knows the recipe"),
                ("3", "Show the flaw at work", "Her family secret gives Marcus a hold on her", "Mei Lin refuses help and the queue walks away"),
                ("4", "Break a trust", "The founder signed the letter that ruined her mother", "The buyer's name is in Darren's folder"),
                ("5", "Reach the worst moment", "Marcus tells the room that she lied", "Vivian holds the card over a flame"),
                ("6", "Pay off, then reopen", "She tells the truth. A new candidate snaps his fingers", "She asks for help. A second tin is found")],
          colw=[1.0, 2.5, 4.4, 4.2],
          tip="More than six episodes? Repeat jobs 2 to 5 with a bigger cost each time, and keep job 6 for the end.",
          x="Give each episode a job. Episode 1 asks the question the whole series answers. Episode 2 makes the goal cost something. Episode 3 shows the lead's flaw causing harm. Episode 4 breaks a trust. "
            "Episode 5 reaches the worst moment, where everything could be lost. Episode 6 answers the question and opens a new one. The Last Cup and The Kueh Heiress have different genres and the same six jobs. "
            "For a longer series, repeat jobs two to five, raising the cost each time."))
    _after(B, "Escalation Carries Over: Every Cliffhanger Is the Next Hook",
     dict(k="table", t="Good Practice for Episodes: Nine Habits", s="Use this as a checklist before you write a single line of dialogue.",
          head=["Habit", "What to do", "In the course series"], colw=[2.6, 5.4, 4.1],
          body=[("Last frame first", "Decide the cliffhanger, then build the minute that earns it", "The Last Cup: the chair turns round"),
                ("One turning point", "One new fact changes what the lead wants. Two is a second episode", "The shophouse is sold in 30 days"),
                ("Start late", "Open inside the argument. Skip the hello and the walk in", "The Last Cup: coffee already on the sleeve"),
                ("Answer one, ask one", "Settle a small question, then open a bigger one", "What does Vivian want? Who has the other half?"),
                ("Stop one beat early", "Cut before the reply, the answer or the name", "The voice note dies: 'Don't trust Vivian…'"),
                ("Swing the emotion", "Hope, then loss. A minute on one note feels like three", "She finds the tin; one card is gone"),
                ("Make it work alone", "A new viewer should follow Episode 4 with no recap card", "Name and want in the first ten seconds"),
                ("Two places at most", "Every new place costs seconds, a picture and some trust", "Episode 1 never leaves the shop"),
                ("Ask what changed", "Compare the first and last frame. Nothing? It is only a scene", "First frame a tin, last frame a warning")],
          tip="At 60 seconds, plan 6 to 8 shots, about 90 spoken words at most and one cliffhanger.",
          x="Nine habits make a strong episode. Write the last frame first, then build towards it. Give the episode one turning point. Start late, inside the argument. Answer one small question and open a bigger one. "
            "Stop one beat before the answer. Move from hope to loss, or the other way, so the minute has shape. Make each episode work alone, because feeds serve them out of order. Keep to two places at most. "
            "Finally, compare the first and last frame and ask what changed. If the answer is nothing, you have a scene and not yet an episode."),
     dict(k="table", t="Six Episode Problems, and How to Fix Each One", s="Read your arc row aloud. If you hear one of these, fix it before you script.",
          head=["What goes wrong", "How it feels to a viewer", "The fix"],
          body=[("The first 10 seconds explain", "I am being told, not shown", "Start on the image the explanation leads to. Cut the rest"),
                ("The lead only reacts", "Things happen to her; I stop caring", "Give her one decision before second 30"),
                ("The turn repeats the hook", "I knew that already", "The turn must be new to the lead AND to us"),
                ("The cliffhanger is a door opening", "So what? Who is it?", "Show who it is, and cut before they speak"),
                ("Everyone is angry throughout", "Loud, then flat", "Play one beat quietly. Silence reads as danger"),
                ("Two stories in one minute", "I lost the thread", "Move the second story to the next episode")],
          colw=[3.2, 3.6, 5.3],
          tip="Fix the plan while it is one row in a table. After filming, the same fix costs a day.",
          x="Six problems weaken most first episodes. If the opening explains, start on the image instead. If the lead only reacts, give her a decision before the halfway mark. If the turn repeats the hook, find a fact that is new to "
            "both the lead and the viewer. If the cliffhanger is only a door opening, show who is there and cut before they speak. If everyone is angry throughout, play one beat quietly. If there are two stories, "
            "move one to the next episode. All six are easy to fix in the arc table and expensive to fix after filming."))
    DEMO1.append(
     dict(k="shot", t="Bring the Bible into LahLah Drama and Let It Check", path="dr-story.png",
          s="Your AI assistant fills in the table. One click brings it into the app, and the app marks it.",
          steps=[("Open Episodes, then Story and characters", "Choose The Kueh Heiress at the top left first."),
                 ("Press Import series-bible.csv", "Pick the file you saved in outputs/. Every box fills in."),
                 ("Read the two labels", "PASS means the rules are met. FIX names what is missing."),
                 ("Edit in the boxes, then Save", "The look words you type here go into every prompt later.")],
          label="LahLah Drama · Story and characters, after an import", src=APP,
          x="Demonstration. The series bible your assistant helps you write is a CSV file, and LahLah Drama reads it in one click. Open Episodes, then Story and characters, and press Import series-bible.csv. "
            "The app fills in the story, the characters and the six episodes and checks them. The words that describe each character's look are kept here once, and the app repeats them in every prompt, "
            "which is how one face stays the same across a series."))
    DEMO2.append(
     dict(k="shot", t="See the Season: Tension Never Drops", path="dr-plan.png",
          s="The Episode plan draws your six rows as a rising line and flags any episode with no question left open.",
          steps=[("Open Episodes, then Episode plan", "One bar per episode, from 1 to 5."),
                 ("Look for a dip or a jump", "A dip loses viewers. Starting at 5 leaves nowhere to go."),
                 ("Read down the ending column", "Six endings in a row. Do any two repeat?"),
                 ("Press Save plan", "The label turns to PASS when all six rows hold.")],
          label="LahLah Drama · The Last Cup, Episode plan", src=APP,
          x="Demonstration. The Episode plan page shows the season at a glance: one bar for the tension of each episode and one row for its hook, surprise, ending and open question. "
            "The bars should climb and never drop. Reading only the endings, one after another, is the fastest way to find a cliffhanger that repeats."))
    DEMO2.append(
     dict(k="prompt", t="Prompt Demo: Ask for an Ending That Cannot Be Ignored", s="Your trainer asks for three endings to one episode, then chooses. You do the same for your own series in Lab 2.",
          text="You are the head writer of a six-episode vertical micro drama.\n"
               "SERIES: a saleswoman who only sees job titles insults a coffee lady, who turns out to run the company.\n"
               "EPISODE 1 SO FAR: she shouts at the coffee lady in the lobby, then walks into her interview.\n\n"
               "Write THREE endings for Episode 1, one of each kind: a REVEAL, a CHOICE, a REVERSAL.\n"
               "For each one give:\n"
               "LAST FRAME: one image, one person, no text on screen.\n"
               "LAST LINE: 8 words or fewer, or silence.\n"
               "OPEN QUESTION: what the viewer must know next.\n"
               "FIRST FRAME OF EPISODE 2: how it picks up.\n\n"
               "RULES: no dreams, no fake-outs, nobody walking in without us seeing who it is.\n"
               "Do not choose for me.",
          side=[("target", "Why it works", "Three named kinds stop the assistant writing one idea three times."), ("hand", "You choose", "The last rule keeps the decision with the writer."),
                ("check", "What we picked", "The chair turns. The coffee lady is sitting in it, apron on.")], label="PROMPT DEMO  ·  the trainer's prompt for The Last Cup",
          x="Demonstration. The trainer asks for three endings of three different kinds: a reveal, a choice and a reversal. Naming the kinds prevents three versions of the same idea. The prompt asks for the last frame and "
            "the first frame of the next episode together, so the join is planned. It ends with 'do not choose for me' because the ending is the writer's decision. In The Last Cup the reveal won: the chair turns, "
            "and the coffee lady is sitting in it with her apron still on."))

# ====================================================================== TOPIC 3: scenes, shots and the storyboard
def _t3(A, B, DEMO1, DEMO2):
    A.insert(0,
     dict(k="table", t="Series, Episode, Scene, Shot, Prompt: Five Levels of One Story", s="Know which level you are working on. Most confusion in a production is two people talking about different ones.",
          head=["Level", "What it is", "The Kueh Heiress", "You decide", "In LahLah Drama"],
          body=[("Series", "The whole story and its one big question", "Can Mei Lin save the shop?", "Premise, cast, look", "Episodes: Story and characters"),
                ("Episode", "One sitting: about 60 seconds, one turn", "EP 1, The Tin", "Hook, turn, ending", "Episodes: Episode plan"),
                ("Scene", "One place, one stretch of time", "The shop at night, before Darren", "Who wants what here", "Scripts, Storyboard"),
                ("Shot", "One camera view, 3 to 10 seconds", "Shot 1: the lid lifts off the tin", "Size, angle, one action", "Shots"),
                ("Prompt", "The instructions that make one shot", "Extreme close-up, hands, tin…", "Five parts, in words", "Prompts")],
          colw=[1.2, 3.1, 2.9, 2.2, 2.7],
          tip="Work from the top down. A prompt cannot rescue a scene that has no purpose.",
          x="A micro drama has five levels. The series is the whole story and its one big question. An episode is one sitting of about sixty seconds with one turn. A scene is one place and one stretch of time: "
            "when the place or the time changes, a new scene begins. A shot is one camera view, three to ten seconds long. A prompt is the instruction that makes one shot. LahLah Drama has a page for each level. "
            "Work from the top down, because no prompt can rescue a scene that has no purpose."))
    _after(A, "Scene Breakdown: From One Arc Row to a Script",
     dict(k="cards", t="Good Practice for Scenes: Six Habits", s="A 60-second episode has room for one or two scenes. Make each one work.", cols=3,
          items=[("One want per person", "Mei Lin wants the truth. Darren wants to leave. Now they can clash.", "users"),
                 ("Enter late, leave early", "Start at the first line that matters. Leave before the goodbye.", "clock"),
                 ("Change something", "Power, knowledge or feeling must move between the first and last line.", "loop"),
                 ("Give the hands a job", "Drying a cup, folding a cloth. Action says what a line should not.", "hand"),
                 ("Hide the information", "Put it in a quarrel or an object, never in a speech.", "search"),
                 ("Use the place", "The counter between them, the shutter half down. A place can take sides.", "store")],
          tip="New place or new time? Then it is a new scene, with its own light and its own backplate.",
          x="Six habits make a scene work. Give each person in it one want. Enter at the first line that matters and leave before the goodbye. Make sure something changes: who holds the power, who knows what, or how someone feels. "
            "Give the actors' hands a job. Hide information inside a quarrel or an object. Use the place itself, such as a counter that keeps two people apart. When the place or the time changes you have a new scene, "
            "and it needs its own light and its own empty-room picture."))
    _after(B, "Shot Size and Angle Set the Feeling Before Anyone Speaks",
     dict(k="table", t="Five Shot Patterns You Can Reuse", s="You do not need a new idea for every cut. Professionals reach for a pattern and change the details.",
          head=["Pattern", "The shots, in order", "Use it when", "In the course series"],
          body=[("Object, face, object", "Insert, close-up, insert", "A thing carries the story", "The tin, Mei Lin, the gap"),
                ("Two singles", "Her close-up, his close-up, her reaction", "Two people talk", "Mei Lin and Darren at the counter"),
                ("Reaction first", "Face, then what they saw", "You want the viewer to lean in", "Rachel's face, then the chair turns"),
                ("Move in by thirds", "Medium, medium close-up, close-up", "Pressure rises on one person", "Marcus waiting, then smiling"),
                ("Before and after", "The moment before, a sound, the moment after", "The action is hard to film", "A hand lifts; a crash; cups on the floor")],
          colw=[2.1, 3.6, 3.0, 3.4],
          tip="'Two singles' solves most AI dialogue problems: one person in each clip, so faces do not swap.",
          x="Five patterns cover most of an episode. Object, face, object lets a thing carry the story. Two singles handles a conversation, with one person in each clip and a reaction at the end. Reaction first shows the face "
            "before the thing it saw. Moving in by thirds, from medium to close, builds pressure on one person. Before and after skips an action that is hard to film: the hand lifts, we hear the crash, and we see the cups on the floor."),
     dict(k="rows", t="Keep the Line: Where People Look and Which Way They Face", dark=True, s="Break this and viewers feel lost without knowing why.",
          items=[("eye", "Match the eyelines", "If Mei Lin looks screen right, Darren looks screen left. They are now facing each other, even in separate clips."),
                 ("route", "Stay on one side", "Draw a line between two people. Keep every camera on the same side of it."),
                 ("loop", "Change size or angle by a lot", "Cutting between two similar views looks like a mistake. Go from medium to close."),
                 ("target", "Write it in the prompt", "'Looking to screen right, just past the camera.' The tool will not guess it.")],
          tip="Got it wrong? Flip one clip in the edit, but check for signs, watches and partings first.",
          x="Viewers build a map of the room from where people look. If one person looks to screen right, the other must look to screen left, so that separate clips feel like a conversation. Imagine a line between the two people and "
            "keep every camera on one side of it. When you cut, change the shot size or angle by a clear amount. Write the direction of the look in the prompt, because the tool will not guess it. A wrong direction can often be fixed "
            "by flipping the clip, after checking that no sign, watch or hair parting gives it away."))
    _after(B, "Coverage: Generate It, Imply It or Build It in the Editor",
     dict(k="cards", t="Good Practice for Storyboards: Six Habits", s="A storyboard is the cheapest place to be wrong. Fix the story here, while a change costs a minute.", cols=3,
          items=[("One panel per shot", "Same number, same order as the shot list. No spare panels.", "layers"),
                 ("Read it with no words", "Cover the captions. If the pictures tell the story, the episode will too.", "eye"),
                 ("Vary the sizes", "Three medium shots in a row feel slow. Go wide, close, closer.", "scale"),
                 ("Mark the top and bottom", "Faces in the upper two thirds. Leave the bottom fifth empty.", "phone"),
                 ("Name who is in frame", "'Rachel, and nobody else.' It stops strangers walking in later.", "user"),
                 ("Board the joins", "Look at panels in pairs. Does the eye know where to go next?", "handshake")],
          tip="Rough is fine: stick figures, or the drawn panels in LahLah Drama. The order and size are what you are testing.",
          x="A storyboard is where mistakes are cheapest. Draw one panel per shot, with the same numbers as the shot list. Read the panels with the captions covered: if the pictures alone tell the story, the episode will work on a silent phone. "
            "Vary the shot sizes. Mark the safe areas, with faces in the upper two thirds and the bottom fifth empty. Write who is in each frame, and nobody else. Then look at the panels in pairs, because viewers experience the joins as much as the shots."),
     dict(k="cards", t="Good Practice for Shots: Six Habits", s="Six lines to check on every row of the shot list before you generate anything.", cols=3,
          items=[("One person, one action", "'She lifts the lid.' Two actions in a clip blur into neither.", "user"),
                 ("Verbs you can see", "'Grips the counter' can be filmed. 'Feels betrayed' cannot.", "eyecheck"),
                 ("One camera move, or none", "Push in for pressure. Hold still for shock. Never both.", "video"),
                 ("Name the light", "Where it comes from and its colour, the same in every shot of the scene.", "lightbulb"),
                 ("Plan the length", "Most shots run 3 to 10 seconds. Film a little extra and trim.", "clock"),
                 ("End on a pose", "A clean last frame gives you somewhere to cut, freeze or hold.", "pause")],
          tip="Read a row aloud to a partner. If they can act it out, the tool has a fair chance too.",
          x="Six habits make a shot easy to generate. Put one person and one action in it. Use verbs a camera can see. Ask for one camera move or none. Name the light and keep it the same for the whole scene. "
            "Plan a length between three and ten seconds and film a little extra to trim. End on a clean pose, so that you have a good place to cut or freeze. If a partner can act out the row after hearing it once, the tool has a fair chance too."))
    _after(DEMO1, "Episode 1 as Eight Vertical Shots",
     dict(k="frames", t="From Rows to Pictures: Five Shots of The Last Cup", s="The same method on the finished sample. Read the pictures first, then the captions.",
          items=[("lc-shot-01.jpg", "ECU · 0–3 s", "Coffee hits a sleeve. The question comes before the person."),
                 ("lc-shot-02.jpg", "MCU · 3–11 s", "Rachel snaps. Slow push-in; she looks down at someone."),
                 ("lc-shot-03.jpg", "MS · 11–19 s", "The coffee lady offers a cloth. A new single, a new size."),
                 ("lc-shot-04.jpg", "MS · 19–28 s", "Daniel kneels to help. The camera drops to his level."),
                 ("lc-shot-05.jpg", "CU · 28–36 s", "Marcus smiles. Closer, because the threat is closer.")],
          tip="No dialogue needed: you already know who is cruel, who is kind and who is dangerous.", src=CUP,
          x="Demonstration. These are the first five storyboard pictures of The Last Cup. An extreme close-up of coffee on a sleeve opens the episode. Rachel snaps in a medium close-up. The coffee lady offers a cloth in a medium shot. "
            "Daniel kneels, and the camera goes down with him. Marcus smiles in a close-up. Without a word of dialogue the viewer knows who is cruel, who is kind and who is dangerous. That is the test of a storyboard."))
    DEMO1 += [
     dict(k="shot", t="Bring In the Script: the App Counts the Words", path="dr-script.png",
          s="The outline and the script are two files from your assistant. LahLah Drama reads both.",
          steps=[("Open Scripts, then Outline", "Press Import CSV and choose beat-sheet.csv."),
                 ("Go to Script", "Press Import script.txt."),
                 ("Read the count", "63 of 90 spoken words here. Shorter is better."),
                 ("Check every line", "Twelve words or fewer, and nothing the picture already shows.")],
          label="LahLah Drama · Scripts, The Last Cup, Episode 1", src=APP,
          x="Demonstration. In Scripts, import the beat sheet into the Outline and the script text into Script. The app times each line, counts the spoken words against the limit for the episode length and checks that no line is longer than twelve words."),
     dict(k="shot", t="Bring In the Shot List: One Row, One Shot", path="dr-shots.png",
          s="The nine columns of your shot list become a page you can edit. The app finds the rows a tool cannot film.",
          steps=[("Open Shots, press Import CSV", "Choose shot-list.csv from outputs/."),
                 ("Read How close", "Very close, face, head and chest, waist up. Does it change from row to row?"),
                 ("Read ONE action", "If you see the word 'and', split the row."),
                 ("Check how it is made", "Film with AI, suggest it, or make it in the editor.")],
          label="LahLah Drama · Shots, The Last Cup, Episode 1", src=APP,
          x="Demonstration. Shots shows the shot list with one row per shot. Import shot-list.csv, then read down one column at a time. The size should change from row to row, the action should be a single verb, and any words the "
            "viewer must read are made in the editor. The app moves shots with readable words to the editor by itself."),
     dict(k="shot", t="See the Storyboard Before You Film", path="dr-storyboard.png",
          s="One panel per shot, grouped by scene. This is the last cheap moment to change your mind.",
          steps=[("Open Storyboard", "Press Generate storyboard with the practice writer. It costs nothing."),
                 ("Read it by scene", "Each scene names its place, its seconds and its light."),
                 ("Cover the captions", "Do the pictures still make sense in order?"),
                 ("Fix the shot list, not the picture", "Go back to Shots, change the row, then build the board again.")],
          label="LahLah Drama · Storyboard, The Last Cup, Episode 1", src=APP,
          x="Demonstration. The Storyboard page groups the panels by scene, with the place, the seconds and the light of each scene. With the practice writer the panels are described in words at no cost; The Last Cup already has drawn pictures. "
            "Read the board with the captions covered. If something is unclear, change the row in the shot list and build the board again."),
    ]
    DEMO2.append(
     dict(k="prompt", t="Prompt Demo: Turn a Flat Row into a Shot", s="Your trainer sharpens one weak row of the shot list. You do this to your own weakest row in Lab 3.",
          text="You are a storyboard artist for vertical 9:16 drama.\n"
               "WEAK ROW: 'Rachel is angry with the coffee lady in the lobby.'\n\n"
               "Rewrite it as ONE shot I can film in 8 seconds or less. Return:\n"
               "SIZE AND ANGLE: and why it suits this moment.\n"
               "WHO: one person, with three fixed look words.\n"
               "ONE ACTION: a verb a camera can see.\n"
               "WHERE THEY LOOK: screen left, screen right, up or down.\n"
               "LIGHT: source and colour.\n"
               "LAST FRAME: the pose we cut on.\n\n"
               "Then name the shot that should come BEFORE it and the shot that should come AFTER it, in 10 words each.\n"
               "RULES: no feelings as actions, no second person in frame, no readable text.",
          side=[("target", "Why it works", "It bans the two usual faults: feelings as actions, and crowded frames."), ("handshake", "The clever part", "Asking for the shot before and after keeps the joins in mind."),
                ("check", "What we got", "Medium close-up. She pulls her stained sleeve away and looks down.")], label="PROMPT DEMO  ·  the trainer's prompt for The Last Cup",
          x="Demonstration. The weak row says Rachel is angry, which a camera cannot see. The prompt asks for a size and angle, one person with three fixed look words, one visible action, the direction of the look, the light and the last frame. "
            "It also asks for the shot before and after, so the row is planned as part of a sequence. The result: a medium close-up in which Rachel pulls her stained sleeve away and looks down at someone below the frame."))

# ====================================================================== TOPIC 4: prompts and clips
def _t4(A, B, DEMO1, DEMO2):
    _after(A, "Same Shot, Two Prompts",
     dict(k="table", t="Good Practice for Prompts: Seven Habits", s="Each habit replaces a word the tool has to guess at with one it can draw.",
          head=["Habit", "Instead of", "Write"],
          body=[("Show, do not label", "She is sad", "She presses her lips together and looks at the floor"),
                ("One action", "She opens the tin, gasps and runs out", "The lid lifts and her fingers stop"),
                ("Give the light a source", "Cinematic lighting", "One warm bulb from above right, teal light from the street"),
                ("Fix the look words", "The same woman as before", "Low ponytail, pale blue shirt, rolled sleeves, silver watch"),
                ("Say where to look", "Looking around", "Looks down at the tin, then to screen right"),
                ("Close the door", "Mei Lin in the shop", "Mei Lin, and nobody else"),
                ("Say what to leave out", "(nothing)", "AVOID: readable text, a second person, looking into the lens")],
          colw=[2.6, 3.6, 5.9],
          tip="Words like epic, stunning and cinematic describe your hope. Describe the picture.",
          x="Seven habits improve almost any prompt. Show a feeling through the body. Ask for one action. Give the light a source and a colour. Repeat the same fixed look words for each character. Say where the person looks. "
            "Name everyone in the frame, then add 'and nobody else'. End with a list of what to leave out. Words such as epic, stunning and cinematic describe what you hope for, and give the tool nothing to draw."))
    DEMO1[0:0] = [
     dict(k="shot", t="Your Shot List Is Already a Set of Prompts", path="dr-prompts.png",
          s="LahLah Drama turns every 'Film with AI' row into a five-part prompt, with the same look words every time.",
          steps=[("Open Prompts", "Press Rebuild from the shot list."),
                 ("Find the five parts", "Shot type, subject, action, lighting, style. Then audio and avoid."),
                 ("Look at the subject", "The fixed look words come from the character page. You cannot forget them."),
                 ("Read before you film", "The app writes a draft. You decide if it says what you mean.")],
          label="LahLah Drama · Prompts, The Last Cup, Episode 1", src=APP,
          x="Demonstration. The Prompts page builds one five-part prompt for each shot you plan to film with AI. The size, action and place come from the shot list. The look words come from the character page, "
            "so they are identical in every prompt. Read each prompt before you use it. It is a draft made from your own plan, and you decide whether it says what you mean."),
     dict(k="prompt", t="Prompt Demo: Rachel's First Shot, Written from Nothing", s="Your trainer writes one prompt by hand and films it. In Lab 4 you write one for your own episode.",
          text=T["demo_prompt"],
          side=[("eyecheck", "Read it as a camera", "Every line is something you could point at."), ("target", "The strongest line", "'Looks down at someone below the frame': we feel the other person without filming them."),
                ("edit", "Before you send", T["demo_before"])], label="PROMPT DEMO  ·  The Last Cup, Episode 1, Shot 2",
          x="Demonstration. The trainer writes the prompt for Rachel's first shot from the shot list row, one labelled line at a time, and films it. " + T["demo_x"]),
     ]
    DEMO1[2:2] = [dict(k="shot", **T["film"], src=APP)]
    DEMO1.append(dict(k="frames", **T["results"]))
    DEMO1.append(
     dict(k="shot", t="Change ONE Part, and the App Keeps the History", path="dr-change-one.png",
          s="A second version should answer a question: did that change help? Two changes at once hide the answer.",
          steps=[("Choose the part", "The menu under the prompt: action, lighting, and so on."),
                 ("Rewrite only that line", "The look words stay locked."),
                 ("Press Save this one change", "The app adds a version. Your Prompt Log builds itself."),
                 ("Film it again and compare", "Keep the better one and write down why.")],
          label="LahLah Drama · The Kueh Heiress, Shot 1", src=APP,
          x="Demonstration. Under each prompt is a control to change one part. Choose the part, rewrite the line and save. The app keeps every version with the part that changed, which gives you the Prompt Log the Practical Exam asks for. "
            "The look words cannot be edited here by accident. If a character's look must change, change it on the character page so that every shot follows."))
    DEMO2.append(
     dict(k="shot", t="Give Each Clip Its Shot Name and Add Them All at Once", path="dr-clips.png",
          s="ep01-shot-02.mp4 means Episode 1, Shot 2. The app reads the name and puts the clip in its place.",
          steps=[("Rename as you download", "ep01-shot-01.mp4, ep01-shot-02.mp4 and so on."),
                 ("Open Export, step 3, Choose clips", "Pick them all together. Each one finds its shot."),
                 ("Say what made them", f"Made with: {T['made_with']}. It goes into the AI label note."),
                 ("Press Add clips", "'4 of 4 clips are in' means you are ready to edit.")],
          label="LahLah Drama · Export, step 3, The Kueh Heiress", src=APP,
          x="Demonstration. File names join the three tools together. Name each clip by its episode and shot, such as ep01-shot-02.mp4. In LahLah Drama press Export, go to step 3 and choose all the clips together. The app matches each name "
            "to its shot, and you can correct any match from the menu. Say which tool made them, because that goes into the AI disclosure note."))

# ====================================================================== TOPIC 5: the edit
def _t5(A, B, DEMO1, DEMO2):
    i = next(n for n, sp in enumerate(DEMO1) if sp["t"].startswith("Three Ways to Edit"))
    DEMO1[i] = T["edit_table"]
    DEMO1[0:0] = [
     dict(k="shot", t="One Button from LahLah Drama to LahLah Video", path="dr-handoff.png",
          s="No importing, no sorting. The clips, the captions and the end card arrive in order.",
          steps=[("Open LahLah Video first", "Settings, then API, and switch on Allow API control. You do this once."),
                 ("In LahLah Drama press Export", "Step 3 should say all your clips are in."),
                 ("Press Open episode 1 in LahLah Video", "It is in the app's step 4. The project opens on the timeline at its planned length."),
                 ("No connection?", "In LahLah Video: File, Open edit… and choose lahlah-edit.json from the export folder.")],
          label="LahLah Drama · Export, steps 3 to 5", src=APP,
          x="Demonstration. When the clips are in, press Open episode 1 in LahLah Video. The episode opens as a project: every shot in order at its planned length, captions from the script, and the end card as text. "
            "A shot with no clip yet shows its storyboard picture, so you can check the timing early. LahLah Video must be open, with Allow API control switched on under Settings, API. If the two apps cannot connect, "
            "open the lahlah-edit.json file from the export folder with File, Open edit."),
     dict(k="shot", t="LahLah Video: Your Rough Cut Is Already There", path="lv-home.png",
          s="Clips on the left, the player in the middle, the timeline along the bottom. Start at the top row and work down.",
          steps=[("Play it once and do not touch it", "Note every second where you want to look away."),
                 ("Trim on the main track", "Drag the edge of a clip, or press S to split."),
                 ("Move down the tracks", "Text, captions, main video, music, voice-over and effects."),
                 ("Click a clip to change it", "Speed, colour, zoom and volume are in the panel on the right.")],
          label="LahLah Video · The Kueh Heiress, Episode 1, as it arrives", src=VID,
          x="Demonstration. LahLah Video opens the episode as a rough cut. Play it once without stopping and note where your attention slips. Then trim on the main track by dragging clip edges, or press S to split at the playhead. "
            "The tracks above hold text and captions; the tracks below hold music, voice-over and effects. Click any clip to change its speed, colour, zoom or volume in the panel on the right."),
    ]
    DEMO2.append(
     dict(k="shot", t="Captions Arrive from Your Script. Check Every One", path="lv-captions.png",
          s="Because the lines came from the script, the words are right. The timing still needs your ear.",
          steps=[("Open Captions", "Each spoken line is a row with its time."),
                 ("Play and watch the first word", "The caption should land as the word is said."),
                 ("Shorten long rows", "Two lines on screen at most."),
                 ("Look at the bottom fifth", "Captions sit above the app's own buttons.")],
          label="LahLah Video · Captions, The Kueh Heiress, Episode 1", src=VID,
          x="Demonstration. The captions come from the script, so names such as Mei Lin and local words are already spelled correctly. Play the episode and check that each caption lands with its first word. "
            "Shorten any caption that needs more than two lines, and keep them clear of the bottom fifth of the frame, where the apps place their buttons."))
    DEMO2.append(
     dict(k="prompt", t="Prompt Demo: Ask for the One Shot Your Cut Is Missing", s="Watching the cut shows you a gap no plan could. Your trainer fills one. You do the same in Lab 5.",
          text="I am editing Episode 1 of a vertical 9:16 micro drama. One join does not work.\n"
               "BEFORE THE JOIN: medium close-up, Rachel in a green blazer looks down, warm daylight from the left.\n"
               "AFTER THE JOIN: medium shot, an older woman in a navy apron holds out a cloth, same lobby.\n"
               "THE PROBLEM: Rachel's sleeve is stained in one shot and hidden in the next.\n\n"
               "Write ONE five-part prompt for a 3-second cutaway that hides the join.\n"
               "It must show an object from this scene, with no faces, in the same light.\n"
               "Use the labels SHOT TYPE, SUBJECT, ACTION, LIGHTING, STYLE, AUDIO, AVOID.\n"
               "Then tell me in one line which sound should start before the cut.",
          side=[("search", "Describe both sides", "The tool cannot see your timeline. Tell it what comes before and after."), ("cube", "Ask for an object", "A cup, a cloth, a hand. No face means nothing to mismatch."),
                ("megaphone", "Hide it with sound", "A cup rolling on stone, started early, carries the eye across.")], label="PROMPT DEMO  ·  a cutaway for The Last Cup",
          x="Demonstration. Some gaps appear only when you watch the cut. The trainer describes the shot before the join, the shot after it and the problem, then asks for one three-second cutaway of an object in the same light. "
            "With no face in the shot there is nothing to mismatch. A sound that starts before the cut helps the eye across."))

# ====================================================================== TOPIC 6: export and publish
def _t6(A, B, DEMO1, DEMO2):
    _after(A, "Export Once, Deliver to Three Platforms",
     dict(k="shot", t="Export and Share: One Window, Five Destinations", path="lv-export-mp4.png",
          s="Press Export in LahLah Video and choose where the episode is going.",
          steps=[("Download MP4", "Always do this first. It is the file you upload for your assessment."),
                 ("Keep 1080p and 30", "Sharp enough for a phone, small enough to upload."),
                 ("Name it properly", "kueh-heiress-ep1.mp4: series, then episode."),
                 ("Find it again", "Movies/LahLah Video on a Mac; Videos\\LahLah Video on Windows.")],
          label="LahLah Video · Export and share", src=VID,
          x="Press Export in LahLah Video. Five destinations appear: download the MP4, YouTube, YouTube Shorts, TikTok and Instagram Reels. Download the MP4 first, at 1080p and 30 frames per second, and name it by series and episode. "
            "That file is your master copy and the file you upload for your assessment. It is saved in Movies/LahLah Video on a Mac and in Videos\\LahLah Video on Windows."),
     dict(k="table", t="Four Ways Out: Post It, or Keep Every MP4", s="The app prepares the file. On TikTok and Instagram you press Post yourself, so you always see it before the public does.",
          head=["Where", "What LahLah Video does", "What you do", "AI label"],
          body=[("YouTube, Shorts", "Uploads it after a one-time set-up, or opens YouTube Studio and shows you the file", "Check the title. Start with Unlisted or Private", "Tick altered or synthetic content"),
                ("TikTok", "Makes the MP4, copies your caption, opens the upload page", "Drag the file in, paste the caption, press Post", "Switch on AI-generated content"),
                ("Instagram Reels", "Makes the MP4, copies your caption, opens Instagram", "Press Create, drag the file in, share", "Add the AI label"),
                ("Every MP4", "Saves one MP4 for each episode project", "Export each episode; keep them in one folder with the captions", "Note it in your publishing pack")],
          colw=[1.8, 4.2, 3.8, 2.3],
          tip="In class, stop before Post. Publish only with the client's approval, and never publish a classmate's work.",
          src="LahLah Video README and Export window, 24 Dec 2026. Platform labels: YouTube Help, TikTok Support; check the upload page on the day.",
          x="There are four ways out of the editor. YouTube can receive the file directly after a one-time set-up with your own Google client ID; without it, the app opens YouTube Studio and shows you the file. TikTok and Instagram "
            "let only approved apps post for you, so LahLah Video makes the MP4, copies your caption and opens the site, and you drag the file in and press Post. If you want the files and nothing else, export one MP4 per episode "
            "and keep them in one folder. Switch on the AI label wherever you post. In class, stop before the Post button."))
    _after(A, "The Publishing Pack: Five Things Around the Video",
     dict(k="shot", t="Write the Caption Once, Where You Export", path="lv-export-tiktok.png",
          s="Choose TikTok and the window asks for your caption. It is copied for you when the upload page opens.",
          steps=[("Choose TikTok", "The same steps work for Reels."),
                 ("Paste your caption", "First line: a question. Then three to five hashtags."),
                 ("Press Export for TikTok", "The file is made and the upload page opens."),
                 ("Drag, paste, label", "Drag the file in, paste the caption, switch on the AI label.")],
          label="LahLah Video · Export for TikTok", src=VID,
          x="Choose TikTok or Instagram Reels in the Export window and a caption box appears. Paste the caption from your publishing pack. When you export, the app makes the file, copies the caption and opens the upload page. "
            "Drag the file in, paste the caption and switch on the AI label before you post."))
    DEMO2.append(
     dict(k="prompt", t="Prompt Demo: A Cover That Wins the Tap", s="Your trainer asks for a cover for The Last Cup. In Lab 6 you write the prompt for yours.",
          text="Vertical 9:16 cover for a micro drama series called THE LAST CUP.\n"
               "MOMENT: the loudest second of Episode 1. A woman in an emerald green blazer realises who is sitting in the chair.\n"
               "SUBJECT: one face, sleek high bun, gold hoop earrings, eyes wide, mouth just open. Fills the top half.\n"
               "OBJECT: one white coffee cup in the lower third, coffee still moving.\n"
               "LIGHT: cool window light behind her, one warm light on her face.\n"
               "TITLE: THE LAST CUP, large, two lines, high contrast, across the middle.\n"
               "KEEP CLEAR: the top 10% and the bottom 20%.\n"
               "STYLE: photorealistic drama poster, shallow depth of field.\n"
               "AVOID: a second face, logos, any other words, a smile.",
          side=[("bolt", "One moment", "A cover shows the question. It never shows the cast."), ("search", "Test it small", "Shrink it to the size of a stamp. Can you still read the title?"),
                ("eyecheck", "Check every letter", "AI misspells. If the title is wrong, type it in the editor.")], label="PROMPT DEMO  ·  a series cover for The Last Cup",
          x="Demonstration. The trainer writes a cover prompt with one moment, one face, one object and a title. The prompt keeps the top tenth and the bottom fifth clear, because the apps cover them. Shrink the result to the size of a "
            "stamp to test the title. If any letter is wrong, generate the cover without a title and type it in the editor."))

def extend(n, g):
    """Called by content_tN.py with its globals: adds the version 3 slides to that topic's lists."""
    {1: _t1, 2: _t2, 3: _t3, 4: _t4, 5: _t5, 6: _t6}[n](g["A"], g["B"], g["DEMO1"], g["DEMO2"])
