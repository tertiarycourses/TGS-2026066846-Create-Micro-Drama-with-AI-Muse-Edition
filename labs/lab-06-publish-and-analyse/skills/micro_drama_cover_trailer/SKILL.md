# Micro drama covers and trailer

A finished series gets no views until people click on it. On drama apps people pick from a grid of covers. On TikTok and Shorts the first frame and the trailer do the work.

Make covers and the trailer once episodes 1 to 3 exist, so they show real moments and the faces match.

## 1. Covers: four versions of one image

- App cover. 3:4. Drama-app grids (about 3:4. Check each app's spec), playlist tiles.

- Vertical cover. 9:16. TikTok, Reels and YouTube Shorts cover frame. Series page.

- Title only. 9:16. The last frame of the trailer, a pinned post.

- No title. 9:16. The end frame the motion poster grows into.

Rules:
- Show the **loudest moment** of episode 1, or the central conflict in one picture: the person, the prop and the threat.
- **Attach the sheet** of everyone on the cover, so the faces match the episodes.
- **The title is lettered big** and reads at thumbnail size: two to four words, high contrast, at the top or the bottom, never across a face. Gold or white lettering on a dark band is the look the top shows use.
- The viewer should know the genre before pressing play: revenge, romance, inheritance.
- Leave the bottom 20% and the right edge clear on 9:16 versions (the app's buttons).
- No real people, no real brands or logos, no famous show's title or style.

Cover prompt (copy-ready, 3:4):
```text
Drama series cover, 3:4, photographic, cinematic.
Foreground: Mei Lin from image 1 (low ponytail, pale blue office shirt, thin silver watch) holding a dented vintage biscuit tin from image 2, looking straight at the viewer, determined.
Behind her, slightly out of focus: Vivian from image 3 (sharp grey bob, cream blazer, jade bangle) watching her, arms folded.
Setting: a heritage kueh shop at night, one warm bulb, teal street light, steam.
Title lettered at the top in large gold serif capitals: THE KUEH HEIRESS. Small line under it: A MICRO DRAMA.
Nothing else written. No logos. [paste look.md]
References: image 1 is Mei Lin, image 2 is the tin (closed), image 3 is Vivian. (Attach MeiLinSheet, TinSheet and VivianSheet by name in your message.)
```
Then the 9:16 version (same prompt, 9:16, title in the upper third), the title-only version, and the no-title version (remove the title line, say "no text").

## 2. The trailer (60 to 90 seconds)

The trailer tells the whole story up to the big reveal, then stops. It switches between a narrator and the characters' own lines.

1. **Write the voice-over**: about 10 short narrator lines, one per shot, with the episode shot that goes under each. After most narrator lines, a real line from the episode plays. Template and a full example: `references/trailer-template.md`.
2. **Generate the narration**: one voice, steady and dramatic. Paste all lines into one audio job.
3. **Make the motion poster**: a 5-second video that ends on the no-title cover, e.g. a slow pull-back from the tin to the whole cast, with the cover attached as the last frame.
4. **Edit** (micro_drama_edit): narration on the timeline first. The matching shot under each line. Mute the episode sound under the narrator and let it play in the gaps. Music under everything. Captions. End with a white flash into the motion poster and the title sliding into place on the last line.
5. **Call to action** on the last line and in the caption: "Watch EP 1 now" or "Tap the series to see what Mei Lin does next."

Trailer prompt for Muse:
```text
Write a 75-second trailer voice-over for The Kueh Heiress, using episodes 1 to 3.
Return a table: line_no, narrator_line (12 words or fewer), real_line_after (an exact line from the scripts, or blank), shot_under_it (episode and shot number).
Rules: 10 narrator lines; tell the story up to the biggest reveal and stop before its answer; at least 5 real lines from the episodes; the last line is a call to watch the series; no spoilers past episode 3.
SCRIPTS: [paste]   SHOT LISTS: [paste]
```

## In Meta Muse

1. **Covers**: ask Muse Image for the covers in one message (up to four pictures), attaching the character sheets by name ("use MeiLinSheet v2 for her face"). Muse Image renders short titles cleanly, but check every letter. If one is wrong, ask for the no-title cover and type the title in the editor.
2. **Narration**: one Muse voice for the narrator ("use one voice ID for every line and tell me which"), all lines in one job, MP3.
3. **Motion poster**: one Muse Video clip, vertical 9:16, ending on the no-title cover ("the last frame matches the attached cover"). Muse picks 5 or 10 seconds.
4. **Edit**: hand the narration, the shots and the motion poster to micro_drama_edit (Route C runs it on Muse's computer).
5. Ask for download links and save the files below.

## Files

```
publish/covers/cover-3x4.png  cover-9x16.png  cover-9x16-title-only.png  cover-9x16-no-title.png
publish/trailer/trailer-vo.csv  narration.mp3  motion-poster.mp4  kueh-heiress-trailer.mp4
```
Log each cover and the motion poster in `prompt-log.csv` (tool `Muse Image` / `Muse Video` / `Muse voice`), one accepted version each.

## Stops

Show the list of pictures and clips before making them and wait for a yes. Stop if Muse reports its usage limit.

## Checks

- At thumbnail size (about 200 px wide) the title is readable and the face is recognisable.
- Every face on a cover matches its sheet.
- The trailer stops before the answer, ends on the motion poster and says where to watch.
- The AI label is on when the trailer is posted.
