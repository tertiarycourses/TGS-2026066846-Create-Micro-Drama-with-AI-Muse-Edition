# Micro drama skills for Meta Muse

Nine custom skills that carry the course method into Meta Muse: write the story, build the reference sheets, storyboard, generate the clips and voices, edit, design the covers and trailer, and publish. Each skill is a folder in Muse's own custom-skill format: a `skill.yaml` (name, title, one-sentence description) and a `SKILL.md` with the method. You do not have to name a skill: ask for the job ("storyboard episode 1") and Muse picks it up.

| Skill | What it does | Lab |
|---|---|---|
| `micro_drama_showrunner` | Runs the show: the show folder, the continuity notes, "make episode N" every day, and two hard stops (storyboard review, clip list approval) | all |
| `micro_drama_story` | Logline, tropes, three characters with a signature detail and a voice card, the six-episode arc, hook / context / escalation / cliffhanger, the five story rules check | Lab 2, Lab 3 |
| `muse_storyboard` | The nine-column shot list, camera angles and moves, one Muse Image frame per shot, the board page, review before any video | Lab 3 |
| `muse_reference_sheets` | Character sheets (front with the head left out, back, face close-up on grey), looks, prop sheets with every state, empty location plates, with Muse Image | Lab 4 |
| `muse_video` | Muse Video clips: five-part prompts, one shot per clip, the sheets attached, no speech in the clip, one change per version, the Prompt Log | Lab 4 |
| `muse_voice` | One fixed voice per character; every line as its own MP3, dubbed in the edit | Lab 4 |
| `micro_drama_edit` | CapCut, LahLah Video, or all in Muse with ffmpeg on its own computer; the cinematic finish: freeze-frame cliffhanger, name cards, captions above the buttons, white-flash flashbacks, music under the voices | Lab 5 |
| `micro_drama_cover_trailer` | Covers in 3:4 and 9:16 (with and without the title) and a 60 to 90 second trailer that ends on a motion poster | Lab 6 |
| `micro_drama_publish` | Release plan, the AI label, free teaser then paid, the publishing pack, a Reel drafted for your approval, reading retention and deciding the next change | Lab 6 |

Every skill writes the course's own CSV files with the course headers, so the lab checkers in each lab's `scripts/` folder still apply.

## Install in Muse

1. Open Muse (muse.ai, the Muse app or WhatsApp) and start a side chat.
2. Attach the zip from `zips/` (for example `muse_video.zip`) and type:
   *Install this as a custom skill in ~/workspace/custom-skills/ and confirm it loads.*
3. Muse unpacks it and checks it with its skill search. Repeat for each skill you want. The skills stay for every later chat.

Tested on 28 Nov 2026: a course skill installed this way was found by Muse's skill search. Muse's own template keeps the metadata in `skill.yaml` and the instructions in `SKILL.md` without frontmatter, which is how these folders are written.

## What Muse can and cannot do in this course (tested 28 Nov 2026)

- **Images (Muse Image):** up to four per message; three sheets in under a minute; it checks its own work against the brief when you ask.
- **Video (Muse Video):** about 5 or 10 seconds per clip, chosen by Muse; vertical 9:16 comes out at 720x1280; up to six clips per message. Attach the sheets every time.
- **Speech:** not reliable inside a clip. Make every line with `muse_voice` and dub it in the edit.
- **Reference names:** describe a reference by what it shows inside the prompt ("Image 1 is the tin"). When the prompt said "Image 1 = TinSheet v2", Muse Video printed "TinSheet" on the tin.
- **Voices:** distinct voice IDs per character; no Singapore accent in the catalogue.
- **Edit:** ffmpeg on Muse's cloud computer; Muse checks frames and loudness but cannot watch or listen, so you do.
- **Usage:** the free plan has a weekly usage limit that refreshes; paid plans raise it. Meta publishes no per-clip cost.

## House rules every skill keeps

- Fictional people, brands and shops only. No real faces, cloned voices or famous shows.
- The AI label goes on at upload.
- No video is made before the storyboard and the clip list are approved. Nothing is published without your approval of that exact post.
