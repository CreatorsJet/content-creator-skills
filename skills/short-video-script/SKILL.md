---
name: short-video-script
description: "Writes ready-to-film scripts for short vertical videos (TikTok, Instagram Reels, YouTube Shorts, LinkedIn and Facebook video): second-by-second beats, spoken lines, on-screen text, shot list and B-roll, loop endings, and versions for talking-head, voiceover or faceless formats, including sponsored versions with disclosure. Use when a creator asks for a tiktok script, tiktok script generator, reel script, Reels or Shorts script, a short-form video idea turned into a script, a faceless video script, or a sponsored short-form video. For long-form YouTube scripts, see youtube-script. For TikTok Shop product videos, see tiktok-shop-affiliate. For hooks only, see video-hooks."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.1.0"
---

# Short video script

Short-form video is judged second by second. Viewers decide in the first 1–2 seconds and keep deciding all the way through, so a good script has **no setup, one idea, a visual change every few seconds, and a payoff**. The most common mistakes are a slow intro, trying to fit three tips into one video, and scripts written to be read rather than filmed.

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

## 1. Brief (ask only what's missing)

- **The one idea** and its payoff. If the creator has several, split them into a series.
- **Platform(s)** and target length. Default: 20–45 seconds unless the content needs more.
- **Format**: talking head, voiceover over B-roll, faceless (hands, screen recording, text on footage), skit or POV, or green screen. Ask what they can actually film.
- **Sponsored, gifted or affiliate?** (If a brand is mentioned and you don't know, ask.)
- Voice: from the profile or 1–2 past videos.

Check `references/platform-specs.md` for length limits and safe zones when the platform matters.

## 2. Structure

Default beat structure (scale it to the length):

| Beat | Time | Job |
|---|---|---|
| Hook | 0–2s | Stop the scroll: spoken line + on-screen text + first frame together |
| Context | 2–5s | Why this matters to the viewer (one line, or skip it) |
| Value | 5–35s | The tip, steps, story or reveal, with a visual change every 2–4s |
| Payoff | last 3–8s | The result, twist or punchline |
| CTA or loop | last 1–3s | One ask (follow for part 2, save, comment a word), or a line that loops back to the hook |

For hooks, use the `video-hooks` skill or its approach: write 3 options and pick one.

Format notes:
- **Talking head**: cut every 2–4 seconds (jump cuts, angle changes, zooms), and add B-roll or text pop-ups over long sentences.
- **Voiceover / faceless**: the visuals must tell the story without sound. Write a shot for every line.
- **Skit / POV**: label the characters, keep it to 2–3 exchanges, and put the punchline in the last 2 seconds.
- **Loop ending**: end mid-sentence or on a line that leads straight into the first frame, so replays feel natural.

## 3. Write it

```
# [Working title]  ·  [Platform] · [~length]s · [Format]
Idea / payoff: …

## Hook options
1. …
2. …
3. …

## Script
| Time | Spoken / VO | On-screen text | Shot / B-roll |
|---|---|---|---|
| 0:00–0:02 | … | … | … |

## Shot list
1. [shot], [angle], [props]
…

## Caption idea
…
```

- Spoken lines: short and conversational, roughly 2.5 words per second. Say the estimated length from the word count.
- On-screen text: 5–8 words per card, inside the safe zone (see the reference).
- Shot list grouped by setup so the creator can film everything in one session.
- Put the main search keyword in the spoken words, the on-screen text and the caption idea: TikTok and Instagram search read all three.

## 4. Sponsored version

When it's a paid, gifted or affiliate video:
- Say the disclosure out loud early and show it on screen ("#ad", "Paid partnership with …"), and remind the creator to switch on the platform's disclosure setting.
- Show the product in use, inside the value section, not as an add-on at the end.
- Include the brand's required talking points, but rewrite them in the creator's voice.
- Never make claims the creator can't stand behind (health, money, before/after).
This is general guidance, not legal advice.

## 5. Series and variations

Offer 2 alternate hooks or angles for A/B testing, and 2–3 follow-up video ideas that turn one video into a series ("part 2" is a strong CTA when it's real).

## Common mistakes

- In sponsored scripts, write the creator's experience as `[your real experience]` rather than inventing one, and remind them to turn on the platform's paid-partnership setting.
- For faceless scripts, ask what footage they already have. If you state a runtime, base it on the actual spoken word count.

## With CreatorsJet (optional)

If the video is a brand deliverable and the CreatorsJet connector is available, offer to add the posted video to the creator's media kit portfolio afterwards.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `video-hooks`: more and stronger hooks
- `caption-and-hashtags`: the caption and hashtags for the post
- `video-repurposing`: cut shorts from a long video instead of writing new ones
- `tiktok-shop-affiliate`: product videos that sell through TikTok Shop
