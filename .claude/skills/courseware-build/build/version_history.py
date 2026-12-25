"""Document Version Control Record rows shared by the Lesson Plan and the Learner Guide.
One row per version, about 250 characters at most (detail goes in courseware/CHANGELOG.md)."""
import course_data as C

VERSIONS = [
    ("1.0", "28 November 2026",
     "Muse Edition, built from the main course v2.0 (same outcomes, topics, timings and assessment). Meta Muse replaces Claude and Higgsfield: Muse Image, "
     "Muse Video, Muse voices and ffmpeg on Muse's computer; nine Muse skills.", C.TRAINER),
    ("2.0", "24 December 2026",
     "LahLah Drama for story, storyboard, shots and prompts; LahLah Video for the edit and export. Genres in detail; good practice for episodes, scenes, "
     "storyboards and shots. Every lab adds an own-prompt challenge; clip and episode are uploaded.", C.TRAINER),
    ("2.1", "25 December 2026",
     "Real app screens replace four drawn or text slides: character sheets and locations from LahLah Drama (Topic 4), sound layers and effects from LahLah Video (Topic 5). Slide numbers, labs and assessment unchanged.", C.TRAINER),
    ("3.0", C.VERSION_DATE,
     "Now three topics: Pre-Production, Production, Post-Production; no content removed. Lab 3 ends with the Pre-Production Pack: character set, location set, a prompt for every shot. Quality check, covers, credits. "
     "A quiz per topic. Practical Exam: three tasks.", C.TRAINER),
]
assert VERSIONS[-1][0] == C.VERSION.lstrip("v"), "add a VERSIONS row for the new course_data.VERSION"
assert all(len(r[2]) <= 260 for r in VERSIONS)
