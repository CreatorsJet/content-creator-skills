---
name: tiktok-trends
description: "Finds TikTok trends worth joining and adapts them to the creator's niche: where to look (TikTok Creative Center, the For You feed, search suggestions, trending sounds), a fit test to decide which trends to skip, 3 niche-specific adaptations per trend, and sound rules for sponsored or business content. Use when a creator asks about TikTok trends, trending sounds, trending audio, what's trending on TikTok, how to use a trend in their niche, trend ideas, or whether to jump on a trend. Also works for Reels and Shorts trends. For writing the full video script, see short-video-script. For a growth plan, see tiktok-growth."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.2.0"
---

# TikTok trends

Trends work when they help the creator's **own niche message** reach new people. Copying a trend that has nothing to do with the account brings views from the wrong audience and confuses the For You feed about who the account is for. The skill is less about finding trends than about **adapting** them fast and well.

A trend only helps if it's real and current. Never invent trends, sounds or "what's viral this week". If you can't check live data, say so and teach the creator how to find trends, then adapt the ones they bring.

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

## 1. Find trends

If you have web access, check current sources and give the date and link for every trend you name. If you don't, give the creator this 10-minute routine and ask them to paste what they find:

1. **TikTok Creative Center** (ads.tiktok.com/business/creativecenter → Trends): trending hashtags, songs, creators and videos, filterable by country, industry and period. It shows whether a trend is **rising or already peaking**.
2. **For You feed, with intent:** scroll the niche for 10 minutes and save any format, sound or phrase that shows up 3+ times from different creators.
3. **Search bar:** type the niche keyword and look at suggestions and the "Others searched for" panel.
4. **Sound pages:** open a sound and check how many videos use it and whether recent ones are still getting views. Fewer videos with a rising count means it's early.
5. **Niche creators** who post daily. Formats they start often spread to bigger accounts.

Trend types differ in how long they stay useful: **sounds and memes** usually fade fastest, **formats and templates** last longer, **topics and seasonal moments** are predictable (plan them ahead), and **search trends** last longest. Judge each trend from its curve in the Creative Center rather than assuming a lifespan, and don't give the creator lifespans as facts.

## 2. Fit test

For each candidate trend, score it quickly and say why:
- **Niche fit:** can it carry the creator's usual topic or point of view? (essential)
- **Timing:** rising, peak or fading? Fading sound trends aren't worth it; formats can still work late.
- **Effort:** can it be filmed today with what the creator has?
- **Brand safety:** does it touch something risky (mockery, dangerous challenges, sensitive news)? Skip it if so.
- **Sound rights:** see step 4.

Only recommend the trends that pass niche fit. It's fine to say "skip all of these" and explain why.

## 3. Adapt

For each trend that passes, write 3 niche-specific adaptations:
- **Swap the subject:** keep the format and put the creator's topic in it.
- **Expert twist:** use the format to make a useful point (myth vs fact, a before/after, a mistake).
- **Audience POV:** a relatable situation the creator's audience lives through.

For each one, give the on-screen text, the shot list in 3–5 beats, the sound (named only if it's verified), and a caption angle. For the full script, use `short-video-script`. For hooks, use `video-hooks`.

**Speed vs fit:** a good adaptation posted while the trend is rising beats a perfect one a week late, but a fast video off the niche is worse than none. Tell the creator to film while the trend's curve is still rising, and check the curve again before posting.

## 4. Sounds, rights and sponsored content

- **Business accounts** and **sponsored or branded content** should use TikTok's **Commercial Music Library** (or original or licensed audio). Popular songs on personal accounts are licensed for personal, non-commercial use, not for ads or paid partnerships. Using them in brand content can get the audio muted or cause rights problems for the brand.
- Turn on the **content disclosure / paid partnership** setting for sponsored trend videos.
- Credit original creators when the trend is built on someone's specific video (stitch or duet), and never reupload other people's footage.

## 5. Output

```
## Trend sources checked
[date, links, or "not checked live: here's how to find them"]

## Trends that fit
### 1. [trend name] (type · rising/peak · source + date)
Fit: ... · Effort: ... · Sound: [name, or CML alternative for brand content]
Adaptations:
a) [on-screen text] / beats: ... / caption angle: ...
b) ...
c) ...

## Skip
- [trend]: why not
```

End with which one to film first and the deadline for posting it.

## Common mistakes

- Don't give lifespan or timing figures for trends as facts.
- For sponsored posts, cover music rights fully: the Commercial Music Library, Spark Ads or whitelisting needing licensed audio, and checking the brand contract for music clauses.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `short-video-script`: script the chosen adaptation
- `video-hooks`: on-screen text for the first second
- `tiktok-growth`: check whether trends actually bring followers
- `content-calendar`: plan seasonal and predictable trends ahead
