# Muse reference sheets

Faces changing between scenes is one of the biggest problems in AI micro drama, and viewers stop watching the moment they notice. The cure is to build every recurring person, prop and place once, as a sheet, and attach that sheet to every picture and clip it appears in.

**If it shows up twice, it gets a sheet.**

## 1. Plan the sheet list

From the shot list and the series bible, list every person, prop and place that appears in more than one shot. Kueh Heiress, episode 1:

- MeiLinSheet. character. in shots 1, 2, 6, 8.

- DarrenSheet. character. in shot 4, and episodes 2 to 6.

- TinSheet. prop, with states. closed, open, one card missing.

- ShopNight. location. every interior shot.

Name each reference once and use exactly that name everywhere in the chat (MeiLinFace, MeiLinOutfit, MeiLinSheet). With several characters and versions, a clear name stops an older version from slipping into a scene. Inside a prompt, describe each attached image by what it shows ("image 1 is her face"): in the course test a name written inside a video prompt was printed on the prop.

## 2. Character sheet: face, outfit, then the sheet

Rules for every character sheet:

1. **Plain grey background.** Not white, not black.
2. **Three panels, 16:9:** full-body FRONT, full-body BACK, and a FACE CLOSE-UP.
3. **Leave the head out of the full-body front panel.** The face comes only from the close-up. If the sheet shows two faces, the video model may take one face in one shot and the other in the next. One face reference keeps the face the same.
4. **One signature detail** nobody else has (Mei Lin's thin silver watch).
5. Same outfit in both body panels. Photographic. No text, no logo, no watermark.

Steps:

1. **Face** - a portrait on its own, 3:4. Describe age, origin, skin tone, eye colour, hair, build. Generate three or four options and let the user pick. Reject any washed-out or plastic face. Name it MeiLinFace.
2. **Outfit** - a flat-lay of the clothes and the signature accessory on grey, 3:4. Name it MeiLinOutfit. A small detail such as jewellery gets its own close-up, attached as well.
3. **Sheet** - combine face and outfit into the three-panel sheet, 16:9, with MeiLinFace and MeiLinOutfit attached in that order. Name it MeiLinSheet.

Sheet prompt (copy-ready):
```text
Character reference sheet, 16:9, plain mid-grey studio backdrop, even soft studio light, photographic, natural skin texture.
Three panels side by side:
LEFT: full-body front view of the woman wearing the outfit from image 2, standing straight, arms relaxed. The head is left out of this panel: the frame stops at the neck.
MIDDLE: full-body back view, same outfit, same low ponytail seen from behind.
RIGHT: close-up of the face from image 1, front view, neutral expression, shoulders visible.
The woman: 27, Singaporean Chinese, shoulder-length black hair in a low ponytail, pale blue office shirt with sleeves rolled to the elbow, dark trousers, thin silver watch on the left wrist.
Exactly one face in the whole sheet, in the right panel. No text, no logo, no watermark.
References: image 1 is her face, image 2 is the outfit. (Attach MeiLinFace and MeiLinOutfit by name in your message.)
```

## 3. Looks: the same person, changed

A flashback outfit, hair let down, glasses off, an injury, a younger self: edit the approved sheet, do not start again. Attach MeiLinSheet and ask for only the change: "Same woman, same face and build. Change only: hair down, no ponytail, school uniform. Keep the three panels and the grey background." Name it MeiLinTeenSheet. Put the two sheets side by side: it must clearly be the same person.

## 4. Prop sheets: every angle and every state

One image per prop, on grey, showing it from several angles AND in every state it appears in across the episode. A wine glass would be full, empty and shattered. The tin:

```text
Prop reference sheet, 16:9, plain grey background, photographic, even light, no text.
Six views of one dented vintage biscuit tin, faded red and gold, round, palm-sized dents on the lid:
front closed; three-quarter closed; top-down closed; lid off with a row of handwritten recipe cards inside;
top-down open with one empty gap in the row of cards; the lid alone, inside face up.
Handwriting on the cards is not readable. No brand names.
```

A prop that carries a face (a portrait on the wall) is made with that character's sheet attached, so the painting matches.

## 5. Location plates: empty rooms, three-quarter view

A location is an EMPTY wide still. People come from their own sheets. Use a three-quarter view that shows more of the layout than a straight-on shot, so the model does not have to guess the rest of the room when the angle changes.

```text
Location plate, 9:16, empty interior of a small heritage kueh shop in a Singapore shophouse at night, three-quarter view from the doorway.
Glass display counter on the left with bamboo steamer baskets, green-and-white mosaic floor, wooden shelves with glass jars, one warm tungsten bulb above the counter, blue street light through the shutter slats.
No people. No readable signs or text. [paste look.md]
```
A one-off space (a dressing room seen once) needs no plate: attach the main location as a style reference and describe the new room in the clip prompt.

## In Meta Muse (muse.ai, the Muse app or WhatsApp)

Muse makes pictures with Muse Image. Tested on 28 Nov 2026: three sheets came back in under a minute, each with Muse's own check against the brief.

1. **One message, up to four pictures.** A multi-panel sheet counts as ONE picture when you ask for it as one sheet. Send the face, outfit, prop and location prompts together. Send the sheet after you have picked the face.
2. **Name each picture in the message** ("IMAGE 1 (MeiLinSheet): ..."). Muse keeps the name, and you refer to it later: "attach MeiLinSheet v2".
3. **Ask Muse to check its own work**: "For each one, tell me whether it matches the brief and what you would change." In the course test it caught the watch swapping wrists and the empty gap missing from the tin. Check by eye as well.
4. **Refine by editing, one change at a time**: "Regenerate MeiLinSheet with ONE change only: the thin silver watch is on her LEFT wrist in every panel. Keep everything else identical. Call it MeiLinSheet v2."
5. **Download**: "Give me download links for all files made in this chat." Save each with its sheet name.
6. **One face per sheet.** If a finished sheet shows a face in the left or middle panel, ask for it once more with the problem stated. If it fails again, accept and note it, or crop that panel out.

Muse's free plan has a usage limit that refreshes. The paid plans raise it. Keep sheet attempts to three.

## Fix a sheet by describing it

Point at the problem in plain words ("the left panel still shows her face", "the watch is on the wrong wrist", "the ponytail is too high") and regenerate only that sheet with the change. Muse keeps the chat's pictures, so attach the earlier version instead of starting again.

## Log every sheet (course Prompt Log)

`prompt-log.csv`, columns exactly:
```
shot,version,tool,prompt,result_vs_script,change_made,accepted
```
Use a shot id that contains `char` for character sheets (the checker looks for it): `char-mei-lin`, `char-darren`. Props and places: `prop-tin`, `bg-shop-night`. Tool = `Muse Image`. One row per version. Later versions record the ONE change. Exactly one `yes` per sheet.

## Stops

- Tell the learner how many pictures the episode needs (about four sheets) before starting. Stop if Muse reports its usage limit.
- Stop after faces (user picks) and after each sheet (user approves) unless the user asked to run without stops.

## Checks

```bash
python3 scripts/prompt_log_check.py outputs/prompt-log.csv   # after the video shots are logged too
```
By hand: one face per character sheet. Grey background. Signature detail visible. Prop states match the script. Locations are empty. Fictional people only: never a real person's face, a celebrity look-alike or a real brand.
