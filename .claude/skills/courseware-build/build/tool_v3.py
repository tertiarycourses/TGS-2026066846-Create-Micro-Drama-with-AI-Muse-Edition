"""What differs in this edition's version 3 slides and labs: the video tool. Muse Edition."""
import mock_data as M  # noqa: F401  (keeps the import order of the content modules)

_AUDIO = "AUDIO: quiet lobby, a cup rolling on stone, no music, no speech."
DEMO_PROMPT = ("Attach the two pictures first: the character sheet, then the empty lobby.\n"
 "REFERENCES: Image 1 is the woman, Image 2 is the lobby.\n"
 "SHOT TYPE: medium close-up, slow push-in, vertical 9:16, face in the upper third.\n"
 "SUBJECT: the same woman as Image 1: sleek high bun, emerald green blazer, gold hoop earrings. Her left sleeve is stained with coffee.\n"
 "ACTION: she pulls the stained sleeve away and looks down at someone below the frame.\n"
 "LIGHTING: soft morning daylight from tall windows on the left, warm ceiling glow.\n"
 "STYLE: photorealistic drama, natural skin, shallow depth of field, muted warm colours, restrained acting.\n"
 "CAST: Rachel, and nobody else.\n" + _AUDIO + "\n"
 "AVOID: readable text, logos, distorted hands, camera shake, looking into the lens.")

TOOL = dict(
 id="muse", name="Meta Muse", made_with="Meta Muse", writer="Muse", clip_note="5 or 10 seconds",
 demo_prompt=DEMO_PROMPT,
 tools_short={3: "Muse · LahLah Drama · a spreadsheet", 4: "LahLah Drama for the prompts · Muse Image, Video and voices · a spreadsheet", 6: "Muse · LahLah Video · a spreadsheet"},
 admin_film="Muse makes the character sheets, the clips and the voices from those prompts.",
 admin_sub="Muse is free with a weekly usage limit (muse.ai, the Muse app or WhatsApp; 18 and over, check the sign-up screen).",
 admin_notes="Check before Day 1 that every learner can sign in to Muse (18 and over; launched in Singapore on 28 October 2026, MarketScreener, company release). Muse's free plan has a weekly usage limit and Meta publishes no "
   "per-clip cost: in the course test on 28 Nov 2026, the trainer's account read 23% of the weekly limit after the full Lab 4 and Lab 5 test plus a week of other use. Keep the trainer's test assets (labs/trainer-reference/muse-test/) ready for anyone who reaches the limit.",
 account_t="Meta Muse account", account_d="muse.ai, the Muse app or WhatsApp. Free plan, 18 and over. Sign in and send one message today.",
 demo_before="Attach both pictures. Ask Muse for one clip, not a batch.",
 demo_x="In Muse, attach the character sheet and the empty lobby, paste the prompt and ask for one clip. Her line is made separately as a voice file and laid in during the edit, because Muse Video does not voice lines reliably.",
 film=dict(t="Save One ZIP, Then Film in Muse", path="dr-film-muse.png",
   s="Everything Muse needs leaves LahLah Drama in one file. No copying from six pages.",
   steps=[("Press Export, stay on Meta Muse", "Step 2 is called Film the shots."),
          ("Press Save the Muse ZIP", "It lands in Downloads. Unzip it and open START-HERE."),
          ("Work down prompts.txt", "For each clip, attach the pictures it names, paste the prompt, send."),
          ("Save each clip by its name", "The name is at the top of each prompt: ep01-shot-01.mp4.")],
   label="LahLah Drama · Export, step 2, Meta Muse",
   x="Demonstration. Press Export in LahLah Drama and stay on Meta Muse. Save the Muse ZIP, unzip it and open START-HERE. The file prompts.txt lists one prompt for each clip, with the pictures to attach and the file name to save it under. "
     "Send one clip at a time, look at it, then send the next. Muse's free plan has a weekly limit, so try one shot before you make them all."),
 results=dict(t="With a Sheet and Without: Three Clips from the Course Test", s="All three came from five-part prompts in Muse. Only one had every reference picture attached.",
   items=[("muse-frame-01.jpg", "Shot 1 · version 3", "Tin sheet attached. The right tin, one clear gap, no lettering."),
          ("muse-frame-04.jpg", "Shot 4 · no sheet for him", "Right clothes and folder, wrong man. This is not our Darren."),
          ("muse-frame-06.jpg", "Shot 6 · all three sheets", "Her hair, shirt and the shop match every other shot.")],
   tip="The blank notice in Shot 4 is on purpose. The words are typed in LahLah Video.",
   src="Course test in Meta Muse (free plan, Singapore), 28 Nov 2026. All people are AI-generated.",
   x="Demonstration. Three frames from the course test in Muse. Shot 1 had the tin sheet attached and shows the right tin with one clear gap. Shot 4 was made with no character sheet for Darren: the shirt, the lanyard and the folder follow the prompt, "
     "but Muse chose a man who does not match the character in the bible. Shot 6 had all three sheets and kept Mei Lin and the shop the same. Anyone who appears twice needs a sheet. The notice in Darren's hand is blank on purpose, because readable words are typed in the editor."),
 edit_table=dict(k="table", t="Three Ways to Edit the Same Episode", s="Start with LahLah Video. The other two are there when you need them.",
   head=["Route", "What you do", "Best for"],
   body=[("LahLah Video (the course route)", "Press one button in LahLah Drama; the clips, captions and end card arrive in order. You trim, mix and finish", "Every learner. The labs and the Practical Exam show this route"),
         ("CapCut, by hand", "Import the clips and voice files, build the 9:16 timeline yourself, add captions, mix and export", "Anyone who already knows CapCut or cannot install LahLah Video"),
         ("Entirely in Muse", "Muse runs ffmpeg on its own computer from your edit decision list: cuts, dubbed voices, captions, export", "A rough cut in minutes. You still watch every cut")],
   colw=[3.0, 5.6, 3.5],
   tip="Whatever the route, the edit decision list records every cut and its reason. The checker reads the list, not the tool.",
   x="Three routes lead to the same episode. The course route is LahLah Video, the free course editor: one button in LahLah Drama sends the clips, the captions and the end card to the timeline in order, and you do the editing. "
     "CapCut is a good second choice if you know it already; you build the timeline by hand. Or ask Muse to cut a first version on its own computer from your edit decision list. Muse cannot watch or listen, so in every route you check each cut."),
)
TOOL["lab5_tools"] = " or Muse with the micro_drama_edit skill"
TOOL["lab4_start"] = dict(
 body="In LahLah Drama open Prompts and press Rebuild from the shot list. Read the draft for each shot. Then press Export, stay on Meta Muse, press Save the Muse ZIP and unzip it. "
      "START-HERE.txt says what to do and prompts.txt holds one prompt per clip with its file name. The prompts say which pictures are still missing: you make those next.",
 expect="A folder with START-HERE.txt and prompts.txt, and one prompt for every shot marked 'generate'. Compare the Shot 1 prompt with the one in the step below: which lines are the same?")

# --- version 4 (three topics) ---
TOOL["tools_short"].update({3: 'Muse for the pictures · LahLah Drama · a spreadsheet', 4: "Muse Video and Muse voices · LahLah Drama's pack · a spreadsheet"})
TOOL.update(lab3_tools='LahLah Drama for the script, shots, prompts and pack · Muse (muse.ai) to draft the script and draw the sheets (the muse_reference_sheets skill does the same steps) · a spreadsheet',
 lab3_signin="Sign in to Muse (muse.ai, the Muse app or WhatsApp; 18 and over, check the sign-up screen). Start a side chat called Kueh Heiress and draw every sheet in it: tomorrow you film in the same chat. This lab uses 3 or 4 pictures of the free plan's weekly limit.",
 lab4_signin='Open your Muse side chat Kueh Heiress, the one that holds your sheets. The free plan has a weekly usage limit: this lab uses about 3 to 6 clips and 3 voice lines.',
 lab4_scenario='Your Pre-Production Pack is locked. Today Muse films it. You attach the character set and the location set, paste one prompt per shot, judge each clip against its row, change one thing and log it. Then you make the voice lines.',
 lab4_start=dict(body='In LahLah Drama open Film the shots, under 2 Production. Stay on Meta Muse, press Download everything for Muse and unzip the file. START-HERE.txt says what to do, prompts-ep01.txt holds one prompt per clip with its file name, and the pictures sit in character-set and location-set. Put TinSheet in the same folder.',
  expect='One folder with every prompt, the character set and the location set. No prompt says a picture is missing. If one does, go back to that shot before you film it.'))
