# Clip prompt format

## Order of lines

- SHOT TYPE. yes (course). Size (ECU/CU/MCU/MS/WS/insert), angle, ONE camera move, "vertical 9:16", where the face sits.

- SUBJECT. yes (course). Who or what, by reference number and identity words, "and nobody else".

- ACTION. yes (course). ONE action per shot. One shot per clip.

- LIGHTING. yes (course). Key source, direction, colour. Same as the location plate.

- STYLE. yes (course). The look.md sentence, lens, grain.

- REFERENCES. when attaching. "Image 1 is the empty shop, Image 2 is the woman, Image 3 is the tin". Name the sheets (ShopNight, MeiLinSheet v2, TinSheet) only in your message, never inside the prompt: Muse Video can print a name on screen.

- CAST. when people appear. Every person in the clip, then "and nobody else".

- DIALOGUE. not in the clip. The line is a separate muse_voice file. In ACTION write "her lips move as if saying one short line" if the shot needs it.

- VOICE. in muse_voice. One fixed voice card and voice ID per speaker.

- AUDIO. yes. Room tone, SFX on actions, "no music, no speech" (music and lines are added in the edit).

- AVOID. optional. Readable text, a second person, outfit change, looking into the lens.

The course Prompt Log checker requires SHOT TYPE, SUBJECT, ACTION, LIGHTING, STYLE and "9:16" in every video prompt.

## Worked clip (Kueh Heiress EP1, shot 4, one action, no speech)

Muse Video picks its own length and does not voice lines reliably, so each clip is ONE shot with no speech. Darren's line is a separate voice file dubbed over it in the edit.

```text
REFERENCES: Image 1 is the man, Image 2 is the empty shop.
SHOT TYPE: medium shot, eye level, locked-off camera, vertical 9:16, his face in the upper third.
SUBJECT: the same man as Image 1 (30, short hair, white shirt, lanyard, property folder), and nobody else.
ACTION: he steps through the half-open shutter and holds out a blank sheet of paper; his lips move as if saying one short line.
LIGHTING: one warm tungsten bulb above the counter, blue street light behind him through the shutter slats.
STYLE: early-2000s film look, warm bulb light, teal shadows, soft 35mm grain, shallow depth of field.
CAST: Darren, and nobody else.
AUDIO: room tone, shutter rattle as he enters, no music, no speech.
AVOID: readable text on the paper, a second person, a change of outfit, looking into the lens.
```

Then in the edit: lay `voice-darren.mp3` ("Thirty days, Mei Lin. After that, the shop is sold.") over the clip where his lips move, and mute the clip's own sound under the line.

## Settings checklist (Muse Video, tested 28 Nov 2026. Check on the day)

- length. 5 s or 10 s, chosen by Muse. Plan 5 s and trim.

- aspect. write "vertical 9:16" in SHOT TYPE. Result 720x1280, 24 fps.

- per message. up to 6 clips.

- references. the sheets made in the same chat, numbered in the prompt in the order you name them.

- sound. generated with every clip. Use it for room tone and effects only.

- dialogue. not reliable: use muse_voice and dub it in.

## Continuity between clips

- Attach the same sheets, in the same order, to every clip in the scene.
- Take a still of where each person stands at the end of a clip ("give me the last frame of shot 4 as an image") and attach it to the next clip.
- Say in the prompt where each person stands and which hand holds the prop.
