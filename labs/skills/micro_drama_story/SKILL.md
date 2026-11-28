# Micro drama story

Making a drama is easy now. Making one people want to watch is the hard part. This skill builds the part the video tools cannot generate: a question worth waiting for, a character worth worrying about, and an ending that makes the next episode feel urgent.

## 1. Premise: the four-part logline

Write the premise as one sentence, 35 words or fewer:

> When [event that cannot be undone], a [flawed lead] must [visible goal] before [deadline], or [what is lost].

The Kueh Heiress: "When her grandmother dies, a spreadsheet-minded analyst must recreate a lost kueh recipe before the shophouse is sold in 30 days, or lose the last thing her family built."

Stress-test it: one question that lasts to the last episode. Five different setbacks. An opponent who believes they are right. A clock. Three speaking characters and two locations at most.

## 2. Pick a trope people already watch

Build on a situation viewers recognise in one second. The list with examples is in `references/tropes.md`: Cinderella (someone ordinary gets an unexpected chance), love against the odds, rivalry, revenge, secret identity, second chance, inheritance. The Kueh Heiress is inheritance plus rivalry. Pick one trope, then make it specific to the place and the people.

## 3. Characters

For each of three characters (lead, opponent, ally) write:

- **want** - what they chase on screen, something a camera can show
- **obstacle** - what blocks them
- **flaw** - what they must overcome. The lead's flaw causes a setback in episode 3 or 4
- **look** - hair, clothes and ONE signature detail nobody else in the show has (Mei Lin's thin silver watch, Vivian's jade bangle, Darren's property folder). The video model uses that detail to tell people apart.
- **first_line** - 10 words or fewer
- **voice card** (kept in `show-notes.md`) - how they sound: age, pace and texture described physically. "Mei Lin: 27, quick and clipped, flat when she is hurt." (Muse's voices have no Singapore accent, so pace and texture carry the character.) The voice shows the personality: viewers can tell the good guy from the bad guy by ear. Use the same voice card in every scene. Push it up or down for the emotion, never rewrite it.

Make the viewer care early: show the lead do something kind or fair and get treated badly for it.

## 4. The arc: six episodes, stakes that never fall

One row per episode: title, hook, turn, cliffhanger, stakes (1 to 5, never lower than the episode before), open_question (ends with "?").

- **Episode N's cliffhanger is episode N+1's hook.** Write the next episode's first three seconds as the image that answers or twists the last one.
- No fake-outs: no dream, prank, joke, "it was nothing", "just kidding" or "imagined".
- No cliffhanger type twice in a row: rotate revelation, choice, reversal, arrival, threat.
- Episode 6 answers the series question and may plant one new question.

## 5. The episode spine: four parts

Every episode is built on four parts. Details and timings are in `references/episode-spine.md`.

- HOOK (0 to 3 s). Open on the loudest moment. The viewer sees it without knowing how we got here, so they stay to find out. Hands open a dented tin: one card is missing.

- CONTEXT / build-up. Who is who and what is at stake. Keep the emotion swinging every 20 to 30 s: a start, hope, a hit, a chance. Mei Lin alone in the dark shop, counting the cards again.

- ESCALATION. Something the viewer does not see coming: a new character, the conflict grows, the turn. Link beats with "but" or "therefore", never "and then". Darren at the door: the shop sells in 30 days.

- CLIFFHANGER (last 5 to 8 s). Stop one moment too early, on a face. A decision about to be made, an identity about to be revealed, a new look about to be seen. Pay off what the viewer hoped for, then open a bigger question. Ah Ma's voice note: "Don't trust Vivian..." - cut on Mei Lin's eyes.

For the course beat sheet, map the spine onto the five course beats: hook (0 to 3), setup (= context), turn and escalation (= escalation), cliffhanger.

## 6. Five story rules check

Run this after every beat sheet and script. Show the table beat by beat and fix only the rules that fail. Full wording and examples: `references/five-story-rules.md`.

- 1. Question first. The first frame makes the viewer ask why, and the answer is held back.

- 2. Make us care. Within 20 s the lead is kind or fair and gets treated badly for it.

- 3. The viewer knows more. At least once, the viewer sees a danger the character cannot (the bomb under the table).

- 4. Every beat turns. Each beat changes things (good to bad or bad to good) and joins the last with "but" or "therefore".

- 5. Payoff, then reopen. The ending gives one win or answer, then opens a bigger question and stops.

Spend most of your time on episode 1. That is where you win or lose the viewer.

## 7. Prompts (copy-ready)

**Five premises**
```text
You are the head writer of a vertical micro drama studio. Read the brief, then pitch FIVE premises for a six-episode series.
For each: a title of 4 words or fewer; a logline of 25 words or fewer in the form "When [event], a [flawed character] must [goal] before [deadline], or [what is lost]"; the trope it uses; and the one question that keeps a viewer watching to episode 6.
Rules: the kueh shop is the setting, not the hero; no health or halal claims; no real people or brands; three speaking characters and two locations.
BRIEF:
[paste data/series-brief.txt]
```

**Characters with a signature detail and a voice card**
```text
For the premise I chose, draft THREE characters: lead, opponent (who believes they are right) and an ally whose loyalty is unclear.
Table columns: name, age, role, want, obstacle, flaw, look (hair, clothes and ONE signature detail no other character has), first_line (10 words or fewer), voice_card (age, pace, texture, accent described physically).
Rules: fictional Singapore names; the lead's flaw causes at least one setback; no two characters share a colour or accessory.
MY PREMISE: [paste]
```

**Episode spine and beat sheet**
```text
Turn this Episode 1 arc row into a 60-second beat sheet. Columns: beat, start_sec, end_sec, what_happens, purpose.
Beats in order: hook (0 to 3), setup, turn, escalation, cliffhanger (last 5 to 8 seconds).
Rules: the hook opens on the loudest moment and is an image, not an explanation; an emotional swing every 20 to 30 seconds; the turn starts between second 20 and 30; beats join with "but" or "therefore"; the cliffhanger stops one moment too early, on a face, and leaves the question open; total 55 to 65 seconds.
Then run the five story rules check as a table: rule, PASS/FAIL, the beat it applies to, fix in 12 words or fewer.
ARC ROW: [paste]   CHARACTERS: [paste]
```

**Script**
```text
Write the Episode 1 script from this beat sheet as lines "m:ss  DIALOGUE (Name)  text" or "m:ss  VO (Name)  text".
Rules: 90 spoken words at most for 60 seconds; no line longer than 12 words; nobody says what the picture already shows; every line moves the story or reveals character; the last line is cut off or leaves a question.
Then list the three lines you would cut first.
BEAT SHEET: [paste]
```

## 8. Files you write (course formats, exact headers)

`series-bible.csv` (keep the three `#` legend lines from the template):
```
part,id,name_or_title,a,b,c,d,e
logline,,<logline>,,,,,
character,lead,<name>,<want>,<obstacle>,<flaw>,<look>,<first_line>
character,opponent,...
character,ally,...
episode,1,<title>,<hook>,<turn>,<cliffhanger>,<stakes 1-5>,<open question ending ?>
... episodes 1 to 6
```

`beat-sheet.csv`: `beat,start_sec,end_sec,what_happens,purpose`

`script-ep1.txt`: a title line with the spoken-word count, then one timed line per row, ending with the typed end card (`END CARD (typed in the editor)  EP 2 · TOMORROW 8PM`).

## Checks

```bash
python3 scripts/arc_check.py outputs/series-bible.csv     # must print RESULT: ARC OK
```
By hand: the logline is 35 words or fewer. The script is 90 words or fewer and reads aloud inside the episode length. The five story rules table has no FAIL left.

The human chooses the premise and every cliffhanger. Muse pitches options and stress-tests them. It does not decide.
