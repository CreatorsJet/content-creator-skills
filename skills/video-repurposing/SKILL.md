---
name: video-repurposing
description: "Turns one long video, podcast, livestream or webinar into many pieces: ranked short clips with real timestamps from the transcript, plus a carousel, thread, LinkedIn post, newsletter and quote cards, using a bundled SRT/VTT transcript parser. Use when a creator wants to repurpose content, cut a long video into shorts or clips, turn a long video into shorts, find the best moments in a video or podcast, or reuse a video across platforms. For writing a new short video from scratch, see short-video-script."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.1.0"
---

# Repurpose a long video

One good long video holds a week of content. The value of this skill is finding the moments that **stand alone**, with **real timestamps** the editor can cut, and rewriting each piece for its platform instead of pasting the same text everywhere.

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

## 1. Get the transcript

Timestamps have to come from the source, so a transcript with times is the starting point:
- **SRT or VTT file** (YouTube Studio → Subtitles → download; most editors export one too). Best option.
- YouTube's "Show transcript" text pasted in (lines like `1:23 text`).
- A plain transcript without times: still usable for written pieces, but say that clip times will be placeholders.

If you only have a YouTube URL and no way to fetch the transcript, ask the creator to paste it. Never guess what the video says.

Turn the transcript into timed segments with the bundled script:

```bash
python scripts/transcript_segments.py transcript.srt --target 45 > segments.md
```

It reads SRT, VTT or `mm:ss text` lines and outputs numbered segments with start and end times and word counts, which makes it easy to pick and cite clips. `--target` is the rough segment length in seconds.

## 2. Find the clips

Read the segments and pick **5–10 clip candidates**. A good clip:
- **stands alone**: makes sense with no context from earlier in the video,
- has a **hook within its first 3 seconds**, either a line already in the clip or one you can add as on-screen text,
- has **one idea** with a payoff: a tip, a strong opinion, a surprising fact, a funny or emotional moment, or a mini-story,
- runs about **20–60 seconds** (up to 90 for a strong story). Note when a clip needs a cut in the middle to remove a tangent.

Score each candidate from 1 to 5 on hook strength, standalone clarity and payoff, and rank them. Only cite timestamps that appear in the transcript.

## 3. Written pieces

From the same transcript, draft the pieces the creator asked for. If they didn't specify, offer this default pack:
- **Carousel (7–10 slides):** the core framework or list from the video. Slide 1 is the hook, the last slide is a CTA (save, or watch the full video).
- **X/Threads thread** or **LinkedIn post:** the main insight with a personal angle, rewritten for the platform.
- **Newsletter section:** a takeaway with context and a link to the full video.
- **Blog/SEO outline:** H2s based on the questions the video answers, if the creator has a site.
- **Quote cards:** 3–5 lines under 20 words each that can go on an image.

Use the creator's own words and phrases from the transcript. Don't make up stories, numbers or opinions they didn't express.

## 4. Output

```
## Clips (ranked)
| # | Start–End | Length | Hook (on-screen text) | Why it works | Edit notes | Caption idea |
|---|---|---|---|---|---|---|
| 1 | 04:12–04:58 | 46s | "..." | ... | cut 04:30–04:34 (tangent) | ... |

## Carousel
Slide 1: ...

## Thread / LinkedIn post
...

## Newsletter
...

## Posting plan
[Spread over 1–2 weeks: which clip or piece goes out on which day and platform, with the strongest clip first.]
```

If the `caption-and-hashtags` skill is available, offer to write full captions for the top clips.

## Notes

- Podcast audio without video: clips still work with an audiogram or B-roll. Say so.
- For interviews, check the guest is fine with clips being posted. That's normal in interview agreements but worth a reminder.
- Brand-sponsored segments in the original: don't clip them as organic content without the brand's agreement and a disclosure.

## Common mistakes

- Every edit note must give a cut whose stated length matches its timestamps, and clips must not overlap unless you say so.
- Attribute the speaker's personal rules and numbers to them ("my rate is…") instead of stating them as industry facts. Add at least one new angle or reframe in the written pieces rather than copying transcript lines verbatim.
- If a link looks like a well-known video that isn't the creator's, say so and ask for the right one.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `caption-and-hashtags`: captions for the clips
- `instagram-carousel`: design the carousel
- `content-calendar`: schedule everything
