# Micro drama publish

Grow the series for free, then sell the next episode. Read the numbers after every release and change one thing.

## 1. Before the season: test the opening

Before you make a whole season, post two or three versions of episode 1's first seconds (a different hook image or first line each) and see which one keeps more people at second 3. Build the season on the winner.

## 2. Release plan

Write `publish/release-plan.md`:

- **Title every episode the same way**: "The Kueh Heiress · EP 1 · The Tin". Feeds serve episodes singly and out of order. Every episode must carry the series name and number.
- **Put the episodes in a playlist or series** on each platform, in order.
- **Each episode points to the next**: an end card ("EP 2 · TOMORROW 8PM") and a pinned comment with the link.
- **Fixed time, fixed day pattern**: "daily at 8.00 pm for six days". Never release all episodes at once: the wait is what the cliffhanger works on.
- **AI label on** at upload, every platform, every episode and the trailer. TikTok asks creators to label realistic AI-generated content. YouTube asks for disclosure of realistic altered or synthetic content in the upload flow.
- **Original characters only**: no real people, no famous shows, no real brands.
- **The client approves** before anything is public.

## 3. Publishing pack (course format)

`publishing-pack.csv`, two columns, these seven rows:
```
field,value
title,The Kueh Heiress EP 1: One Card Missing
caption,Her grandmother left 41 recipes. Why is one gone?
hashtags,#microdrama #kueh #joochiat #aidrama
cover_frame,second 1: the open tin with one gap - it asks the series question
ai_label,on - every scene and voice is AI-generated and realistic
post_time,8.00 pm daily
pinned_comment,EP 2 tomorrow at 8pm: who is Vivian? Playlist in bio.
```
Rules: title 40 characters or fewer, states the hook, no spoiler. Caption's first line 60 characters or fewer and ends on a question. 3 to 5 hashtags. No clickbait the episode does not deliver. No health or halal claims.

Prompt:
```text
Draft a publishing pack for Episode 1. Return field,value rows: title, caption, hashtags, cover_frame, ai_label, post_time, pinned_comment.
Rules: title 40 characters or fewer, states the hook, no spoilers; caption first line 60 characters or fewer, ends on a question; 3 to 5 hashtags; the AI label is ON because the scenes are realistic and AI-generated; no health or halal claims.
EPISODE 1 BEAT SHEET: [paste]
```

### Posting from Muse (Instagram and Facebook)

With Instagram or Facebook connected to Muse, Muse can turn the publishing pack into a Reel: the exported episode, the 9:16 cover, the caption, the hashtags and the pinned comment. It shows the finished post as an approval card and posts nothing until you approve that exact post. Read the card: the AI label must be ON, and the caption must say the series is AI-generated fiction. TikTok and YouTube Shorts are posted by hand from the same pack.

## 4. Money: free teaser, then paid

The model the drama apps use: the first episodes are free. At a cliffhanger the next episode is locked and the viewer pays to keep watching. The payoff-then-reopen ending is exactly where the paywall goes. Full notes in `references/monetisation.md`.

- Grow free. Post on TikTok, Reels and Shorts in a playlist. Every episode points to the next. Builds the audience the other routes need. Platform creator and revenue-sharing programmes and their thresholds: check current terms.

- Paid series on the platform. Put later episodes in a paid collection at a price you set. The free episodes are the teaser. TikTok offers paid series for eligible creators. Eligibility (followers, age, region) and the revenue split: check current terms.

- Memberships. Members-only episodes or early access (for example YouTube channel memberships). Eligibility and fees: check current terms.

- License to a drama app. Pitch or sell the series to a micro-drama app. The app uses coins or a subscription after the free episodes. The app's submission and revenue terms.

- Branded series. A business pays for a series built around its world, as Ondeh Days does here. Show the client the storyboard before any video is paid for. A written brief, approvals and usage rights.

- Creator subscription. A monthly price on a creator platform. Illustration only: 500 subscribers at $5 is $2,500 a month before fees and costs. Platform fees, tax, refunds.

The hard part is not the paywall. It is a series people keep paying for: that is the story work, episode by episode.

## 5. Read the numbers after each release (Lab 6)

From the per-second retention table and the summary:

- Viewed vs swiped away. retention at second 3.

- Completion rate. retention at the last second.

- Engagement rate. (likes + comments + shares) / views.

- Steepest drops. the largest loss in any 6-second window that starts at second 4 or later, as "from second X to Y, minus Z points".

Then, for each drop: find the beat on screen in those seconds (`beat-sheets-ep1-3.csv`), say what the viewer saw and heard, and name the cause as ONE of three kinds:

- **STRUCTURE** - the beat is in the wrong place or missing (the turn arrives late).
- **SCRIPT** - the line or scene does not earn its time (a voice-over explains what the picture shows).
- **EDIT** - pace, sound, caption or a visible join (a recap card delays the hook. Music drowns a line).

Ask Muse for numbers only. You decide the causes:
```text
Below: per-second retention for three episodes, then views, likes, comments, shares and follows.
For EACH episode report: retention at second 3; completion rate; engagement rate ((likes + comments + shares) / views); and the two steepest drops from second 4 onwards over a 6-second window, as "from second X to second Y, minus Z points".
Numbers only, one table. Do not explain causes.
DATA: [paste data/analytics-ep1-3.csv, then data/analytics-summary.csv]
```
Script alternative: `python3 scripts/retention_report.py data/analytics-ep1-3.csv`.

## 6. Change plan (course format)

`change-plan.csv`, columns exactly:
```
kind,finding,evidence,cause,change_for_episode_4,how_we_will_know
STRUCTURE,Episode 2 lost 11 points in 6 seconds,"Ep 2, seconds 28 to 34",the turn arrives at second 40 after 37 seconds of setup with no new information,Land the turn of Episode 4 by second 25 and reveal the buyer's name at second 22,Episode 4 completion rate 38% or higher
SCRIPT,...
EDIT,...
```
One row of each kind. Each finding has a number. Each evidence names the episode and the seconds. Each change is specific enough for an editor to carry out (never "make it more engaging"). Each "how we will know" names a metric and a figure.

## Stops

Nothing is published without the user's (and the client's) approval. In Muse, approve only the approval card for that one post. Never give Muse a standing permission to post. Paid promotion, paid tools and platform paywalls are the user's decision: list the options and the terms to check. Do not sign up or spend on their behalf.

## Checks

```bash
python3 scripts/change_plan_check.py outputs/change-plan.csv   # must print RESULT: CHANGE PLAN OK
```
By hand: the publishing pack has seven rows, the AI label is on, the title states the hook, and the pinned comment points to the next episode.
