# Muse voice

Muse Video does not voice lines reliably: in the course test the spoken line came out quiet and late. So every line in the script is made as its own voice file and dubbed over the clip in the edit.

## Cast the voices once

- Read the voice cards in `show-notes.md`. Each card gives age, pace, warmth and how the character sounds when hurt.

- Ask Muse to list the voices it has, with gender, age and accent, and to suggest one per character. Ask for a different voice for every character.

- Save the chosen voice ID and speed for each character in `show-notes.md`, for example `Mei Lin = avocado_v2:paloma, speed 115`. Use the same ID and speed in every episode.

- Tell the learner the accent limit. In the course test no voice in the catalogue had a Singapore accent. Speed, wording and pauses carry the character instead.

## Make the lines

- Send one message with every line of the episode, one line per file, each with its character, so Muse uses the saved voice for each.

- Write the exact words in quotes and ask for them word for word. Write pauses as punctuation, such as "One thing. Don't trust Vivian..." for a trailing voice note.

- Ask for MP3 files named by character and line, such as `voice-ah-ma-note.mp3`, and for the length of each file.

```text
Make these voice lines with your text-to-speech, one MP3 per line, word for word.
Mei Lin (voice avocado_v2:paloma, speed 115): "I can fix this."
Ah Ma, voice note (voice avocado_v2:myrtle, speed 80): "Mei Mei, if you are hearing this, the tin is yours now. One thing. Don't trust Vivian..."
Darren (voice avocado_v2:Twenty, speed 110): "Thirty days, Mei Lin. After that, the shop is sold."
Report each file's length and the voice ID you used.
```

## Check and log

- Listen to every file. Muse cannot listen to audio, so you are the check.

- Change one thing per attempt, such as the speed or a comma, and log it.

- Log each line in `prompt-log.csv` with the tool `Muse voice`, the line as the prompt, and `yes` on the accepted version.

- Hand the files to micro_drama_edit. Each line starts where the character's lips move in the clip, and the clip's own sound is muted under it.

## Rules

- Never clone a real person's voice. Use only Muse's catalogue voices, or a voice the speaker has given written consent for.

- Keep one voice per character across the whole series.
