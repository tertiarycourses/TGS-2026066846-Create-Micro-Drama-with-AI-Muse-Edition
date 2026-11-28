#!/usr/bin/env python3
"""Burn captions and name cards into a 1080x1920 episode with ffmpeg's built-in overlay filter.

Works with any ffmpeg build (it does not need drawtext, libfreetype or libass): Pillow draws each line
as a transparent PNG, then ffmpeg overlays each PNG only while its line is on screen.

Usage
  python3 burn_text.py picture.mp4 text.json captioned.mp4

text.json
  {"captions":   [{"start": 3.0, "end": 7.5, "text": "Ah Ma left me forty-one recipes."}],
   "name_cards": [{"start": 3.3, "end": 5.3, "text": "MEI LIN · THE GRANDDAUGHTER"}]}

Placement (1080 x 1920 safe zone): captions are centred with their block between 1150 and 1500 px from the top,
at most two lines, kept 160 px clear of the right edge (like, comment and share buttons). Name cards sit in the
upper third at y = 300. Needs Pillow (pip install pillow) and ffmpeg on PATH.
"""
import json, os, subprocess, sys, tempfile, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FONTS = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]

def font(size):
    for f in FONTS:
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def png(text, path, kind):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    if kind == "caption":
        f = font(60); lines = textwrap.wrap(text, 26)
        if len(lines) > 2:
            print(f"WARNING: caption longer than two lines, split it into two captions: {text!r}")
            lines = lines[:2]
        lh = 74; top = 1500 - lh * len(lines)            # block ends at 1500 px, starts no higher than 1352
        for i, ln in enumerate(lines):
            w = d.textlength(ln, font=f); x = (W - 160 - w) / 2 + 40   # centred in the area left of the buttons
            d.text((x, top + i * lh), ln, font=f, fill="white", stroke_width=5, stroke_fill="black")
    else:
        f = font(46); d.text((80, 300), text, font=f, fill="white", stroke_width=4, stroke_fill=(0, 0, 0, 180))
    img.save(path)

def main(src, spec, out):
    data = json.load(open(spec, encoding="utf-8"))
    items = [("caption", c) for c in data.get("captions", [])] + [("name", c) for c in data.get("name_cards", [])]
    if not items:
        raise SystemExit("text.json has no captions or name_cards")
    tmp = tempfile.mkdtemp(prefix="burn_text_")
    args, chain, last = ["ffmpeg", "-y", "-i", src], [], "[0:v]"
    for i, (kind, c) in enumerate(items, 1):
        p = os.path.join(tmp, f"t{i:02d}.png"); png(c["text"], p, kind); args += ["-i", p]
        nxt = f"[v{i}]"
        chain.append(f"{last}[{i}:v]overlay=0:0:enable='between(t,{c['start']},{c['end']})'{nxt}"); last = nxt
    args += ["-filter_complex", ";".join(chain), "-map", last, "-map", "0:a?", "-c:v", "libx264", "-crf", "18",
             "-pix_fmt", "yuv420p", "-c:a", "copy", out]
    subprocess.run(args, check=True)
    print(f"wrote {out}: {len(items)} text items burned in")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
