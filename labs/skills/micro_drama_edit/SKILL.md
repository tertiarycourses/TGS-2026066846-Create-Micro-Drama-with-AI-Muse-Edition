# Micro drama edit

Six separate clips become one episode when the cuts, the sound and the look agree. Choose a route, then apply the same finishing recipe.

## Choose the route

- A. CapCut by hand. you. learning the craft. The assessed timeline. Task 4 asks for a screenshot of YOUR editing timeline with the episode in the preview: use A or B.

- B. LahLah Video. you. a CapCut-style timeline that opens the hand-off file in one step. the LahLah Video timeline counts as your editing timeline.

- C. All in Muse. Muse, from your edit decision list. a fast rough cut on Muse's computer with ffmpeg. Dubbing the voice files. finish or screenshot it in A or B for the exam.

## The cinematic finishing recipe

Details, timings and settings are in `references/cinematic-finishing.md`.

1. **Hook first.** The first image is the loudest moment and it is over by second 3. Never open on a logo or a recap.
2. **Cut on action.** Leave a movement half-finished in one shot and finish it in the next. Trim every shot to its beat. No shot over 10 s, average under 8 s.
3. **Match the joins.** Same colour adjustment on every shot from the same place. Flip a shot to fix an eyeline. Cover a bad join with a sound that starts before the cut.
4. **Name card** the first time each character appears ("MEI LIN · the granddaughter"), small, upper third, 2 s.
5. **Flashback** = a dreamy look (lower contrast, a little glow, warmer or desaturated) with a white flash going in and a white flash coming out, so it is clear we went back in time.
6. **Captions** for every line, because many people watch with the sound off: two lines at most, large, high contrast, above the app buttons. Keep the top 10% and the bottom 20% of the frame clear, and the lower right (like, comment, share). Correct every name and Singlish word by hand.
7. **Sound**: dialogue first (peaks near -6 dB), room tone under everything so silence never drops to nothing, a sound effect on each action, music last and 12 to 18 dB below the dialogue.
8. **The cliffhanger ending**: freeze the last frame on the reaction face, pull the colour out (black and white), hold 1.5 to 2 s, then the end card typed in the editor: "EP 2 · TOMORROW 8PM".
9. **Export** 1080x1920, 30 fps, MP4 (H.264, AAC). Watch it on a phone held upright before anyone else sees it.

## Route A: CapCut by hand

1. New project, ratio 9:16. Import `clips/`, `audio/` and the stills. Drop shots in shot-list order.
2. Trim to the beat sheet. Cut on action. Log every cut in `edit-decision-list.csv` as you go.
3. Adjust: copy one colour adjustment onto every shot from the same location.
4. Text: a name card for each first appearance. Auto captions, then correct by hand. Place them above the bottom 20%.
5. Flashback: Effects > a soft glow or dream filter on the flashback clips, and a white flash transition in and out.
6. Last shot: freeze frame on the face, Adjust > Saturation all the way down, 2 s, then the typed end card.
7. Audio: voices, room tone, SFX, music under the voices.
8. Export 1080p, 30 fps, MP4. Screenshot the timeline with the episode in the preview (Practical Exam Task 4).

## Route B: LahLah Video from the hand-off

1. `muse_video` writes `lahlah-edit.json` (schema `lahlah-edit/1`) next to the clips.
2. Open it: File > Open edit..., or drag it onto the window. Every shot lands on the timeline in order with its trims, transitions, captions and music.
3. Muse cannot reach an app on your own computer, so you drive LahLah Video yourself: use the command bar ("go to 52 seconds", "split here", "make it black and white", "add text 'MEI LIN' at 3 seconds". Type `help` for the list). The freeze frame is a timeline action: right-click the clip.
4. Check the frame at the hook (t = 1), each name card and the last frame, then export with the TikTok preset at 1080p.
5. "Prefer CapCut?" LahLah Video has a button that hands the trimmed clips and a captions file to CapCut.

## Route C: entirely in Muse

Muse has its own cloud computer with ffmpeg (8.1.2, with libx264, libass and audio support, as Muse reported), so it can cut, dub, caption and export the episode from one message. Tested on 28 Nov 2026 with a two-shot rough cut. Muse cannot watch or listen. It checks by extracting frames and measuring loudness, so you still watch every cut.

1. **Give Muse the edit decision list**, not a vague request: which clip, its in and out points, what replaces its sound, where each voice file starts, the caption text and position, the ending, and the target loudness. Example (Lab 5):

```text
EDIT with ffmpeg, 9:16 at 1080x1920, 24 fps:
- Shot 1 trimmed to its best 3 seconds, then Shot 6 (5 s).
- Mute Shot 6's own sound; lay voice-mei-lin.mp3 ("I can fix this.") at 1.0 s into Shot 6, over quiet room tone. Keep Shot 1's lid scrape.
- Burn in a caption for the line: white text, dark outline, inside the safe zone (not the bottom 20%, not the right edge).
- Freeze the last frame for 1 second, colour pulled out, then 1 second of black with the end card "EP 2 · TOMORROW 8PM".
- Export one MP4, loudness about -14 LUFS (in the course test Muse reached -15.8 and said going further would clip the peaks).
Report the duration, resolution, loudness and the exact ffmpeg commands, and give me the download link.
```

2. **Check what comes back**: duration, 1080x1920, loudness between about -16 and -14 LUFS, the caption above the buttons, the line landing on her lips. Ask Muse for frames at the hook, the caption and the last second if you cannot watch it on a phone yet.
3. **Fix in plain words, one change at a time**: "Move the line 0.4 s later so it starts when her lips move." Muse re-renders only what changed.
4. Exact commands for the freeze-frame ending, white flashes, name cards, captions and music ducking are in `references/ffmpeg-recipes.md`. Paste a recipe into the chat when you want a specific effect. `scripts/burn_text.py` is the fallback when an ffmpeg build lacks `drawtext` and libass (Muse's build has libass).

For the Practical Exam, open Muse's export (or the clips) in CapCut or LahLah Video and screenshot that timeline (Task 4 asks for YOUR editing timeline).

## The edit decision list (course format)

`edit-decision-list.csv`, columns exactly:
```
shot,in_sec,out_sec,length_sec,reason_for_the_cut,continuity_fix
1,0,3,3,cut the moment the gap is seen: the question is asked,
4,20,27,7,cut on his hand reaching out: the paper finishes the move in shot 5,flipped shot 4 so Darren looks screen-left towards Mei Lin
8,53,60,7,freeze on her eyes; colour pulled out; end card typed,
META:captions_in_safe_zone,,,,yes,
META:dialogue_peak_db,,,,-6,
META:music_below_dialogue_db,,,,15,
META:export,,,,1080x1920 30fps mp4,
```
Every cut has a reason. At least one continuity fix is logged. Total 55 to 65 s. Hook 3 s or less.

## Stops

Regenerating a clip uses Muse's usage limit: fix in the edit first (trim, flip, re-time, cover with sound) and regenerate only when the shot itself is wrong. CapCut, LahLah Video and Muse's ffmpeg renders cost nothing extra.

## Checks

```bash
python3 scripts/edit_check.py outputs/edit-decision-list.csv   # must print RESULT: EDIT OK
ffprobe -v error -show_entries stream=width,height,r_frame_rate -show_entries format=duration -of compact outputs/kueh-heiress-ep1.mp4
```
The file must be 1080x1920, about 30 fps and 55 to 65 s. Then: captions readable and inside the safe zone. No line drowned by music. The last frame is the frozen face.
