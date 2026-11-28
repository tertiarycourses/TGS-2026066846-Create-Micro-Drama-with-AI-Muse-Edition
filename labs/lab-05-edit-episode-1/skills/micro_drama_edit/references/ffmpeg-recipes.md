# ffmpeg recipes (route C, local)

Run from the episode folder. Every clip is normalised first so the pieces join cleanly.

## 1. Normalise and trim each clip (one per shot-list row)
```bash
# shot 1: keep 0.5 s to 3.5 s of the source
ffmpeg -y -ss 0.5 -to 3.5 -i clips/shot-01-v3.mp4 \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p" \
  -c:v libx264 -preset medium -crf 18 -c:a aac -ar 48000 -ac 2 work/01.mp4
```
A clip with no sound track needs a silent one so the concat keeps audio:
`-f lavfi -i anullsrc=r=48000:cl=stereo -shortest` (add as a second input and map it).

## 2. Freeze the last frame in black and white (the cliffhanger)
```bash
ffmpeg -y -sseof -0.1 -i work/08.mp4 -frames:v 1 -update 1 work/last.png
ffmpeg -y -loop 1 -framerate 30 -t 2 -i work/last.png -f lavfi -t 2 -i anullsrc=r=48000:cl=stereo \
  -vf "hue=s=0,scale=1080:1920,format=yuv420p" -c:v libx264 -crf 18 -c:a aac -shortest work/08b-freeze.mp4
```

## 3. Flashback: dreamy look with a white flash in and out
```bash
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 work/03.mp4)
ffmpeg -y -i work/03.mp4 -vf "eq=contrast=0.85:saturation=0.75:brightness=0.03,gblur=sigma=1.2,\
fade=t=in:st=0:d=0.4:color=white,fade=t=out:st=$(echo "$D-0.4" | bc):d=0.4:color=white" \
  -c:v libx264 -crf 18 -c:a copy work/03-flash.mp4
```

## 4. Name cards and captions: see step 6
Many ffmpeg builds (Homebrew's included) have no `drawtext` filter and no libass. Both name cards and captions are therefore burned in after the join, in step 6, with `scripts/burn_text.py`, which needs only Pillow and the built-in `overlay` filter.

## 5. Join the shots
```bash
printf "file '%s'\n" work/01.mp4 work/02-name.mp4 work/03-flash.mp4 work/04.mp4 work/05.mp4 work/06.mp4 work/07.mp4 work/08.mp4 work/08b-freeze.mp4 work/endcard.mp4 > work/list.txt
ffmpeg -y -f concat -safe 0 -i work/list.txt -c copy work/picture.mp4
```

## 6. Captions and name cards, placed above the app buttons
Write `text.json`, one entry per spoken line and one per first appearance:
```json
{"captions":   [{"start": 3.0, "end": 7.5, "text": "Ah Ma left me forty-one recipes."}],
 "name_cards": [{"start": 3.3, "end": 5.3, "text": "MEI LIN · THE GRANDDAUGHTER"}]}
```
```bash
python3 scripts/burn_text.py work/picture.mp4 text.json work/captioned.mp4
```
Captions: white, 60 px, black outline, at most two lines, block ending 1500 px from the top, kept clear of the right-hand buttons. Name cards: 46 px, upper third (y = 300). The script warns when a caption needs more than two lines: split it. Tested 28 Nov 2026 with ffmpeg 8 (Homebrew, no drawtext) and Pillow 12.

If your ffmpeg lists `ass` under `ffmpeg -filters`, an ASS subtitle file with `PlayResX: 1080` and `PlayResY: 1920` and `MarginV: 470` is an alternative (`-vf ass=captions.ass`). Do not burn a plain SRT with pixel margins: SRT is scaled to a 288-line canvas, so the margins come out wrong.

## 7. Music under the voices (ducking) and export
```bash
ffmpeg -y -i work/captioned.mp4 -i audio/score.mp3 -filter_complex \
"[0:a]asplit=2[d1][d2];[1:a]volume=-15dB,apad[m];\
[m][d1]sidechaincompress=threshold=0.04:ratio=8:attack=20:release=400[duck];\
[d2][duck]amix=inputs=2:duration=first:normalize=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart kueh-heiress-ep1.mp4
```

## 8. Check before you report
```bash
ffprobe -v error -show_entries stream=width,height,r_frame_rate -show_entries format=duration -of compact kueh-heiress-ep1.mp4
for t in 1 3 30 58; do ffmpeg -y -ss $t -i kueh-heiress-ep1.mp4 -frames:v 1 check-$t.png; done
```
Look at the frames: hook image at 1 s, name card at 3 s, caption placement, the frozen black-and-white face at the end.
