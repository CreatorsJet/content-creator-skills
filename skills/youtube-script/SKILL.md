---
name: youtube-script
description: "Writes filmable long-form YouTube scripts and outlines built to keep viewers watching: hook options, structure, a timed script with A-roll and B-roll columns, pattern breaks, CTA, sponsor read and chapters. Use when a creator asks for a YouTube script, video outline, talking points, a youtube script generator, help scripting a video, or wants to turn notes, a blog post or a transcript into a video, or to tighten an existing draft. For YouTube Shorts, Reels or TikTok scripts, see short-video-script. For titles and thumbnails, see youtube-title-thumbnail."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.2.0"
---

# YouTube script

The job is a script the creator can actually film. YouTube rewards scripts that keep people watching, so every section has to earn the next minute. Generic, padded scripts are the main thing to avoid.

## Creator profile

If `.agents/creator-profile.md` exists (or the user shared a creator profile earlier in the conversation), read it first and only ask for what's missing or specific to this task. If there's no profile and this task needs several facts about the creator, suggest setting up a creator profile once. Do this quietly: never tell the creator a profile file wasn't found.

## How to answer

- Lead with the direct answer and match the length to the request. Include only sections that fit what was asked; skip template sections you'd have to fill with placeholders.
- Keep the workings behind the scenes: don't mention files, scripts, checkers, playbooks, profiles, other skills, or which sources you couldn't reach. Tell the creator what to do or check instead ("confirm it in TikTok Studio").
- Never invent facts about the creator (experiences, results, prices, places, backstory). Use clear `[placeholders]`, especially in sponsored content where endorsements must be true.
- Present rules of thumb as starting points to test, not facts, and never turn the creator's own habits or rules into industry norms.
- Only state a count (characters, words, seconds, hours) after actually counting it. Totals must add up, rankings must follow the scores, and the answer must not contradict itself.
- If the creator asks for just the answer ("just give me a time"), give the best default first, then the caveat.
- Match the audience's locale (US or UK spelling and words, currency).

## 1. Get the brief (ask only what's missing)

Before writing, make sure you know:
- **Topic and the one promise.** What will the viewer have or know by the end? One sentence. If you can't state it, the title and the script will both be vague.
- **Target length** (long-form; for a Short, use `short-video-script` instead).
- **Format:** talking head, tutorial/screen recording, vlog, list, story, review, comparison, documentary/explainer.
- **Audience level:** beginner, intermediate or expert. This decides how much you explain.
- **Creator's voice.** Ask for a past script, a transcript or a channel link if they have one. Match their words and rhythm, not a generic "YouTuber voice".
- **Title/thumbnail idea, if one exists.** The first 30 seconds have to deliver on what the title and thumbnail promised. If there isn't one yet, suggest using the `youtube-title-thumbnail` skill first or alongside.

If the user just wants a quick draft, make reasonable assumptions, say what they are in one line, and write.

## 2. Pick a structure

Read `references/structures.md` and pick the structure that fits the format. Tell the user which one you used and why in one line.

## 3. Write the script

**Hook (first 15–30 seconds).** This is the most important part. It must:
- confirm the title and thumbnail promise straight away (viewers who feel tricked leave),
- create an open loop: a question, a stake or an outcome shown first,
- skip "Hey guys, welcome back", channel intros and sponsor reads.

Offer 3 hook options of different types (outcome first, problem or stakes, contrarian claim, story cold open) and use the strongest in the script.

**Body.**
- Deliver value in escalating order. Keep the best point for late in the video but tease it early.
- Add a **pattern break every 30–90 seconds**: a cut to B-roll, a graphic, a change of location or angle, a quick story, a question to camera. Mark them in the script.
- Re-hook at section transitions ("but this next one is the mistake that cost me…").
- Cut anything that doesn't move toward the promise. Fewer, deeper points beat a long list.

**CTA.** One main ask, placed where it fits naturally, usually after a payoff rather than at the start. For the end, point to a specific next video (end screen) rather than "subscribe".

**Sponsor segment (if any).** Place it after the hook and first payoff, never before value. Write a natural transition and include a clear spoken disclosure ("this video is sponsored by…").

## 4. Output format

Use this layout so the creator can film from it:

```
# [Working title]
Promise: [one sentence]  ·  Target length: [x min]  ·  Structure: [name]

## Hook options
1. ...
2. ...
3. ...

## Script
| Time | Spoken (A-roll) | Visual / B-roll / on-screen text |
|---|---|---|
| 0:00 | ... | ... |

## Chapters (for the description)
0:00 ...
```

- Estimate time from word count: about **150 spoken words per minute** (fast talkers ~170). State the estimated runtime.
- Chapters must start at 0:00, need at least 3 entries, and each chapter must be at least 10 seconds long, or YouTube won't show them.

## 5. Review pass

Before handing over, re-read as a viewer and fix:
- any 20+ second stretch with no new information or visual change,
- jargon the stated audience won't know,
- claims, numbers or "studies show" lines you can't source. Flag them for the creator to verify instead of making them up.

## Common mistakes

- Write enough spoken words for the requested length (about 150 per minute). If the script is shorter, say how much shorter and what to add; don't pad with placeholders. Keep runtime claims in the hook consistent with the script.
- In sponsored videos, remind the creator to tick YouTube's 'includes paid promotion' setting. Write the sponsor read as spoken copy, with `[placeholders]` only for their real experience.
- Hook claims must match the script ("four mistakes" means four sections).

## With CreatorsJet (optional)

When the video is about a product or brand the creator works with, offer to draft the disclosure line and the sponsor read. If the CreatorsJet connector is available and the creator wants to add the finished video to their media kit portfolio, offer to do it after it's published.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `youtube-title-thumbnail`: package the video before filming
- `youtube-seo`: description, chapters and tags for publishing
- `video-repurposing`: turn the finished video into clips and posts
- `video-hooks`: more hook options
