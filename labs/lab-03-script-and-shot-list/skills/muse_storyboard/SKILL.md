# Muse storyboard

The storyboard is the most important check of the day. You make your choices at the cheapest point, before any video exists. A wrong frame takes seconds to redo. A wrong clip burns minutes and a share of Muse's usage limit.

## Inputs

- `beat-sheet.csv` and `script-ep1.txt` (micro_drama_story)
- The reference sheets in `refs/` (muse_reference_sheets): every person, prop and place in the episode
- `look.md`: the one film-look sentence

## 1. The shot list (course format)

Write `shot-list.csv` with exactly these nine columns:

```
shot,start_sec,end_sec,framing,subject,action,location,sound,coverage
```

Rules (they are what `shot_check.py` tests):

- 6 to 8 shots, 55 to 65 seconds in total, in order, no gaps.
- Shot 1 is 3 seconds or less: the hook.
- No shot longer than 10 seconds.
- One character and ONE action per shot. Do not write "then", "and then" or a semicolon in the action cell. Do not write "both", "together" or "two-shot". A conversation is two singles.
- Any words the viewer must READ (a notice, a phone screen, a sign, a caption, the end card, a waveform) are `coverage = editor`, never generate.
- Every other shot is `generate`, or `imply` if a sound, a reaction or a cutaway can tell it instead. At least one shot is imply or editor.
- `framing` uses ECU, CU, MCU, MS, WS or insert.

## 2. Camera angles and moves

Choose an angle and a move for every shot. The glossary with what each one says is in `references/camera-glossary.md`. The short version:

- **Close-up on the face builds tension.** Go tighter as the episode climbs: MS for the set-up, CU at the turn, ECU on the eyes at the cliffhanger.
- **End on a face.** The last frame is a reaction, held one moment too long.
- **Low angle** = power (Vivian at the counter). **High angle** = small, trapped (Mei Lin among the empty trays). **Top-down** = a clue laid out (the cards in the tin). **Over-the-shoulder** = who is listening. **Insert** = the prop that matters.
- **Move the camera.** A slow push-in on a simple shot makes it feel cinematic. A pull-back reveals who else is in the room. A whip pan joins two people in an argument. Keep at most one move per shot.

## 3. Storyboard frames

One still per generate or imply shot, 9:16. Use a cheap, fast image model. This is a sketch of the shot, not the shot.

Rules for every frame:

1. **Name everyone in the frame and add "and nobody else"**, or a stranger walks in.
2. **Attach the sheets** of every person, prop and place in the frame, in the order the prompt names them.
3. **Attach the previous frame** as a reference, so people and props stay where they were.
4. Write the angle and the move in words. The still shows the first frame of the move.
5. Paste the `look.md` sentence.
6. No readable text in any frame.

Frame prompt template (Kueh Heiress, shot 6):
```text
Storyboard frame, vertical 9:16, first frame of the shot.
SHOT TYPE: close-up, eye level, slow push-in; face in the upper third.
SUBJECT: Mei Lin from the attached sheet (low ponytail, pale blue office shirt, rolled sleeves, thin silver watch), and nobody else.
ACTION: she looks from the sale notice to the open biscuit tin.
LIGHTING: one warm bulb above the counter, teal street light through the shutter.
STYLE: [paste look.md]. No readable text.
REFERENCES: image 1 is the woman, image 2 is the tin (open, one card missing), image 3 is the empty shop, image 4 is the frame for shot 5. (Name the sheets in your message, not in the prompt.)
```

### In Meta Muse

1. Send up to four frame prompts per message (Muse makes at most four pictures per message), 9:16, and say "attach MeiLinSheet v2, TinSheet and ShopNight from this chat" for every frame.
2. Ask Muse to report, per frame, whether the face matches the sheet and what it would change.
3. Ask Muse to lay the approved frames out as a board Artifact (one row per shot: picture | camera move | action | line) and to export `storyboard.csv` and `shot-list.csv` as files.

### Without Muse (offline mode)

- Write the board as text only (a description per frame), or
- Run LahLah Drama with the mock providers (lahlah-drama skill): it draws placeholder stills with the shot number and safe-zone bands, which is enough to check framing and timing, or
- Sketch six 9:16 boxes on paper. Stick figures are fine.

## 4. storyboard.csv and the board page

```
shot,camera_angle,camera_move,frame_prompt,line,frame_file
1,top-down,locked-off,"Top-down ECU: hands with a thin silver watch lift the lid of a dented biscuit tin...",(SFX lid scrape),frames/shot-01.png
6,eye level,slow push-in,"Close-up of Mei Lin ... and nobody else",(phone buzz),frames/shot-06.png
```

Then lay the frames out on one page the way a studio does: one row per shot with **picture | camera move | action | line**. An HTML page (`storyboard.html`) or a slide is fine.

## Stops

**STOP, storyboard review, before any video.** Show the board. Check every face against its sheet. Ask the user to check too. Then ask: "Approve the storyboard, or tell me which frames to redo." Redo only the broken frames. Never start video from an unapproved board.

## Checks

```bash
python3 scripts/shot_check.py outputs/shot-list.csv    # must print RESULT: SHOT LIST OK
```
By hand: every frame names its cast and "nobody else". The last frame is a face. Faces sit in the upper two-thirds. Nothing important sits in the bottom 20% or under the right-hand buttons.

Hand the approved shot list, storyboard.csv and frames to **muse_video**. An approved frame can be the start frame of its clip.
