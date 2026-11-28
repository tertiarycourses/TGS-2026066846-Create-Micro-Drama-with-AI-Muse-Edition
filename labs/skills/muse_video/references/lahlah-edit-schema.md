# lahlah-edit/1: the hand-off file LahLah Video opens

Field and menu names below are LahLah Video's own (its README, checked 28 Nov 2026). The menu item still reads "From Claude / Higgsfield" and the download folder is named higgsfield-downloads; both work the same for Muse clips.

Source: LahLah Video README ("The hand-off file") and examples/lahlah-edit.example.json (github.com/alfredang/LahLahVideo).

Only `schema` and `clips[].src` are required.

```json
{
  "schema": "lahlah-edit/1",
  "title": "string",
  "platform": "tiktok | youtube | youtube-shorts | reels | microdrama",
  "aspect": "9:16",
  "fps": 30,
  "higgsfield_project": { "name": "string", "url": "https://higgsfield.ai/..." },   (optional: leave it out for Muse clips)
  "clips": [
    { "id": "S01-SH01", "scene": 1, "shot": 1, "src": "https://...mp4 or a path", "duration": 5.0,
      "trim_in": 0, "trim_out": 5.0, "transition_in": "cut | crossfade | slide | zoom | wipe | dip",
      "caption": "optional on-screen text over this clip", "voiceover": "optional VO line" }
  ],
  "audio": [ { "src": "path or URL", "start": 0, "volume": 0.6, "type": "music | vo | sfx" } ],
  "captions": [ { "start": 0.0, "end": 2.5, "text": "..." } ]
}
```

How LahLah Video reads it:
- Clips go on the main track in array order. `trim_in` / `trim_out` (seconds into the source) win over `duration`. `transition_in` joins a clip to the one before it (0.5 s).
- `src` can be an `https://` link (downloaded next to the JSON in `higgsfield-downloads/`) or a file path, absolute or relative to the JSON file.
- `caption` becomes on-screen text over that clip. `captions` fills the Captions track. If missing, each clip's `voiceover` becomes its subtitle.
- `aspect` sets the canvas. Without it, `youtube` means 16:9 and every other platform 9:16.
- `audio`: `music` goes on the Music track and ducks under `vo`. `vo` and `sfx` go on the Voice-over & SFX track.

Ways to open it: File > Open edit..., Media > From Claude / Higgsfield > Open lahlah-edit.json, drag onto the window, `lahlahvideo://open?file=<path>`, or the MCP tool `open_handoff` with `path`.
