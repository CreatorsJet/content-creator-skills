---
name: instagram-growth
description: "Diagnoses an Instagram account and builds a growth plan grounded in how Instagram says ranking works: what each surface (Feed, Reels, Explore, Stories, search) rewards, the signals that matter (watch time, likes, sends per reach), the creator's own best time to post from Insights, engagement rate maths, trial reels, and a 30-day plan with weekly checks. Use when a creator asks how to grow on Instagram, about the instagram algorithm, the best time to post on instagram, why reach or followers dropped, how to get more followers or views, their instagram engagement rate, or wants an account audit or instagram strategy. For the profile itself, see instagram-bio. For cross-platform analytics, see analytics-review."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.1.0"
---

# Instagram growth

Instagram doesn't have one algorithm. Each surface (Feed, Reels, Explore, Stories, search) ranks content differently, based on predictions of what each viewer will do. Growth comes from **reaching non-followers** (Reels, Explore, trial reels, search) and then **converting profile visits into follows** (a clear profile and a consistent niche). Most "the algorithm hates me" problems are really one of four things: unclear niche, weak first seconds, content people don't send or save, or a profile that doesn't convert.

Don't promise hacks or a universal best time. Ground advice in what Instagram has said publicly (see `references/ranking.md`) and in the creator's own Insights.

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

## 1. Gather the data

Ask for what's available, ideally from **Insights** (professional account):
- followers now and 30/90 days ago; accounts reached and the **% non-followers**,
- the last 10–20 posts: format, views/reach, likes, comments, **shares (sends)**, saves, follows from the post, average watch time for Reels,
- profile visits and follows over the last 30 days,
- **Most active times** (Insights → Total followers),
- posting frequency and formats used,
- what changed recently (topic, format, frequency, account switch, a viral post).

Screenshots work. If the creator has no data, give a plan to collect 2 weeks of it and a lighter starting plan. Never invent their numbers.

## 2. Diagnose

Work through these in order and say which ones apply:

1. **Reach to non-followers is low** (most views from followers) → content isn't being recommended: check originality (reposts and watermarks from other apps are deprioritised), the first 3 seconds, and whether posts are niche-clear enough to find the right audience.
2. **Views OK, but few sends and saves** → content is watchable but not useful or relatable enough to share. Rework angles toward "send this to a friend who…" and reference value.
3. **Watch time low on Reels** → weak hook or slow start; use the `video-hooks` and `short-video-script` skills.
4. **Good reach, few follows** → the profile doesn't convert, or posts aren't connected to a clear promise. Use `instagram-bio`, pin the best posts, add a reason to follow at the end of Reels.
5. **Inconsistent posting or format chaos** → pick a sustainable cadence and 2–3 repeatable formats.
6. **Sudden drop** → check Account Status for restrictions or recommendation eligibility issues before changing strategy, then look at what changed.

## 3. Engagement rate

Use one formula, say which, and compare the creator with their own past, not with internet "averages":
- **Per post, by reach (recommended):** (likes + comments + shares + saves) ÷ reach × 100.
- **By followers (what brands often use):** (likes + comments) ÷ followers × 100.
Calculate both for the last 10–20 posts and report the median, not the mean, so one viral post doesn't skew it.

## 4. Best time to post

There's no universal best time. Use the creator's **Most active times** in Insights, pick 2–3 slots, and post a little before the peak so the post is fresh when followers arrive. Then test: same format, different slots, for 2–3 weeks, comparing reach in the first 24 hours. If they have no Insights yet, start with their audience's evenings and lunch breaks in the audience's time zone and say it's a starting guess.

## 5. The 30-day plan

Build it from the diagnosis, sized to the hours the creator really has:
- **Format mix per week**, e.g. 3 Reels (reach), 1–2 carousels (saves/sends), Stories most days (connection). Adjust to what their data shows works.
- **2–3 repeatable series** inside their niche, so viewers know what they'll get.
- **Trial reels** to test new topics or hooks on non-followers without affecting followers' feeds (see the reference for how they work), then share winners to followers.
- **Search:** put the niche keyword in the name field, captions and on-screen text (Instagram search reads them); hashtags are limited to 5 and matter less than they used to.
- **Collabs:** 1–2 collab posts with creators in an adjacent niche.
- **Weekly check (15 minutes):** reach to non-followers, sends per reach, average watch time, follows. Keep what works, cut what doesn't.

## 6. Output

```
## Diagnosis
[2–4 issues, each with the evidence from their numbers]

## Key numbers
| Metric | Now | Notes |
|---|---|---|
| Engagement rate (by reach, median) | ... | |
| Non-follower reach % | ... | |
| Sends per reach (median) | ... | |

## Best time to post
[slots from their Insights + how to test]

## 30-day plan
| Week | Focus | Posts | Test |
|---|---|---|---|

## Weekly check
[the 4 numbers to track and what to do if each is low]
```

## Common mistakes

- When the creator asks for a posting time, give a sensible default window first (labelled as a starting point), then how to test it with their own Insights.

## With CreatorsJet (optional)

If the creator wants to turn growth into brand deals, their numbers belong in a media kit. If the CreatorsJet connector is available, `social_list` shows the connected Instagram stats it already has.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `instagram-bio`: convert profile visits into follows
- `video-hooks` and `short-video-script`: stronger Reels
- `instagram-carousel`: posts people save and send
- `analytics-review`: compare platforms and months
- `content-calendar`: plan the 30 days
