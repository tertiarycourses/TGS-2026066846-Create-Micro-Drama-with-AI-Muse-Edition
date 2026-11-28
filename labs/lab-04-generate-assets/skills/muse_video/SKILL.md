# Muse video

You turn the approved storyboard into clips with Muse Video. Nothing is generated before the storyboard is approved.

## What Muse Video does today (tested 28 Nov 2026. Check again on the day)

- Length. About 5 or 10 seconds. The request is a hint, not a setting. Plan each shot for 5 s or 10 s and trim in the edit.

- Aspect. No setting. "vertical 9:16" in the prompt gave 720x1280, 24 fps. Write "vertical 9:16" in SHOT TYPE every time. Check the file.

- Per message. Up to 6 clips. Send one scene's shots together.

- References. Images from this chat (the sheets) can be attached. Always attach the sheets. A clip without them drifts (wrong tin, older hands).

- Sound. Every test clip had generated sound (Muse: "clips come with synthesised sound"). Keep it for room tone and effects. Mute it under dialogue.

- Dialogue. Lip-synced speech is not reliable: the line can be late, quiet or missing. Never rely on it. Generate the line with muse_voice and dub it in the edit.

- Text. Cards and notices can show handwriting or letters. Add "no readable text". Build every word in the editor.

## Inputs

`shot-list.csv`, `storyboard.csv` (muse_storyboard), the sheets made in this chat (muse_reference_sheets: MeiLinSheet, TinSheet, ShopNight), `script-ep1.txt`, the voice cards in `show-notes.md`, and `look.md`.

## 1. One shot, one clip

Keep each clip to ONE shot and ONE action. Muse Video picks its own length, so do not plan multi-shot clips. A 3-second shot is generated at 5 seconds and trimmed.

## 2. The clip prompt

Always the five course parts in this order, then the extra lines. The Prompt Log checker looks for SHOT TYPE, SUBJECT, ACTION, LIGHTING, STYLE and "9:16" in every video prompt.

```text
REFERENCES: Image 1 is the empty shop, Image 2 is the woman, Image 3 is the tin.
SHOT TYPE: close-up, slow push-in, vertical 9:16, face in the upper third of the frame.
SUBJECT: the same woman as Image 2: low ponytail, pale blue office shirt with rolled sleeves, thin silver watch on the left wrist.
ACTION: she looks down at the tin from Image 3, then up towards the door, breathing out once.
LIGHTING: warm tungsten key from above right, teal fill from the street, the shop from Image 1.
STYLE: [paste look.md]; photorealistic drama, shallow depth of field, 35mm film grain.
CAST: Mei Lin, and nobody else.
AUDIO: quiet room tone, a distant motorbike, no music, no speech.
AVOID: a second person, a change of outfit or hairstyle, lettering or labels on any object, readable text, looking into the lens.
```

Rules:
- **Name a sheet only in your message, never inside the prompt.** In the course test the prompt said "Image 1 = TinSheet v2" and Muse Video printed the word TinSheet on the tin. Inside the prompt write "Image 1 is the tin".

- **Attach the sheets and number them** in the prompt in the same order. Say "the same woman as Image 2" and repeat the four identity words (ponytail, blue shirt, rolled sleeves, silver watch).
- **Name everyone in the clip, then "and nobody else."**
- **No speech in the clip.** Write "no speech" in AUDIO. The line comes from muse_voice. If the shot needs her lips to move, ACTION says "she says a short line quietly" and you dub the voice file over it.
- **Write the camera move.** One move per shot. "slow push-in" can overshoot, so add "keep her face in the upper third to the end".
- **No readable text**: notices, phone screens and the end card are built in the editor.

## 3. Ask Muse

Paste in one message, for one scene at a time:

```text
Generate these clips with Muse Video, one per prompt, vertical 9:16.
Attach ShopNight as Image 1, MeiLinSheet v2 as Image 2 and TinSheet as Image 3, from this chat, to every clip. Inside each prompt, describe them by what they show, never by name.
[clip prompts]
For each clip report: length, resolution, whether the face, outfit and props match the sheets, and what you would change. Do not post or send anything.
```

## 4. Judge and fix ONE line

Watch every clip against its storyboard frame and shot-list row (framing, subject, action, light, length). Change one line and regenerate. Examples from the course test:
- "The tin is the wrong one" -> attach TinSheet (version 1 had no references).
- "A word is printed on the prop" -> the prompt named a reference. Describe it by content and add "no lettering or labels on any object" to AVOID.
- "The hands look older" -> SUBJECT: "the hands of a 27-year-old woman, short unpainted nails".
- "The cards show handwriting" -> SUBJECT: "blank cream cards". AVOID adds "handwriting".
- "The push-in ends on her ear" -> SHOT TYPE: "slow push-in that stops at a close-up, face in the upper third".
Stop after three versions: accept, re-plan the shot, or build it in the editor.

## 5. Log every version (course Prompt Log)

`prompt-log.csv`, columns exactly: `shot,version,tool,prompt,result_vs_script,change_made,accepted`
- `tool` = `Muse Video` (or `Muse voice` for a voice line, `Muse Image` for a sheet).
- `change_made`: the ONE line you changed (blank for version 1). `accepted`: exactly one `yes` per shot.
- Last row: `DISCLOSURE,,,All video, images and voices in Episode 1 are AI-generated. AI label ON for TikTok, Reels and Shorts. Caption states 'AI-generated fiction'. No real person, brand or cloned voice.,,,`

## 6. Hand-off

Ask Muse for download links, save the accepted takes as `clips/shot-NN-vV.mp4`, then write `lahlah-edit.json` (schema in `references/lahlah-edit-schema.md`) or go straight to **micro_drama_edit**, which can run the whole edit on Muse's own computer with ffmpeg.

## Stops

- No video before the storyboard is approved.
- Muse's free plan has a usage limit. Tell the learner how many clips the episode needs (about 6) before starting, and stop if Muse reports a limit.
- Never reword a refused prompt to get the same content past the check.

## Checks

```bash
python3 scripts/prompt_log_check.py outputs/prompt-log.csv   # must print RESULT: PROMPT LOG OK
```
By hand: the same face, hair, shirt and watch in every clip. One action per shot. No readable text. No real person or brand.
