---
name: tiktok-growth
description: "Builds a TikTok growth plan from the creator's own data: profile and bio fixes, how the For You feed recommends videos, TikTok SEO (keywords in caption, on-screen text and speech), best time to post from TikTok Analytics, a sustainable posting cadence, which monetization programs the creator qualifies for (Creator Rewards Program, LIVE gifts, Subscriptions, TikTok Shop) and a 30-day plan. Use when a creator asks how to grow on TikTok, about the TikTok algorithm, best time to post on TikTok, TikTok SEO, a TikTok bio, why views dropped, how to get into the TikTok Creator Rewards Program or how to make money on TikTok. For video scripts, see short-video-script. For trends, see tiktok-trends. For captions, see caption-and-hashtags."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.1.0"
---

# TikTok growth

TikTok shows every video to a small test audience first and pushes it further only if those viewers watch, rewatch, share and follow. Growth comes from **videos people finish and share**, in a niche the For You feed can recognise. It doesn't come from posting times, hashtags or "hacks". The most common mistake is changing everything at once after one flop. This skill finds the one or two levers that matter most for this creator, based on their own numbers.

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

## 1. Inputs

Ask for what's missing, in one message:
- Handle, niche, followers, and how long they've been posting.
- **TikTok Analytics** (TikTok Studio → Analytics): the last 28 days of views, followers gained, traffic sources (For You, Following, Search, profile), and the 3 best and 3 worst videos with views, average watch time and % watched in full. A screenshot works.
- Posting frequency and the time they can spend per week.
- Goal: growth, monetization, brand deals, selling their own product.

With no analytics (new account or not shared), give the plan as hypotheses and tell the creator what to measure.

## 2. Diagnose before advising

Read the numbers in this order, because each one depends on the one before:
1. **Retention.** Is average watch time a small share of video length, or is the % watched in full low? Then the hook or the pacing is the problem, not reach. Send them to `video-hooks` and `short-video-script`.
2. **Shares and saves per view.** These are the strongest signal that a video should be pushed further. If they're low, the content isn't useful, relatable or surprising enough to pass on.
3. **Traffic sources.** Mostly For You means reach works. A growing Search share means TikTok SEO is working and should be doubled down on. A high Following share with low For You means the content reaches existing fans but not new people.
4. **Profile conversion.** Lots of views but few follows means the profile and series don't give people a reason to follow (see step 3).
5. **Consistency of niche.** If the best videos are on different topics, TikTok can't tell who to show the account to. Pick the topic of the best performers.

Explain how the For You feed works only as far as it helps: TikTok says recommendations are based on what viewers do (watch time, rewatches, likes, shares, comments, follows), on video information (captions, sounds, hashtags, on-screen text, what's said) and, with less weight, on device and account settings like language and country. Follower count is not a direct factor, which is why small accounts can still get big views.

## 3. Profile and bio

The profile has to turn a viewer into a follower in about 3 seconds:
- **Name field:** the creator's name plus the niche keyword ("Mia | Budget Travel"). It shows up in search.
- **Bio:** who it's for, what they get, and why follow now. Keep it short. Check the current bio length and link rules in `references/monetization.md`.
- **Pinned videos (up to 3):** the best "start here" videos, such as the best performer, a video explaining what the account is, and a series episode 1.
- **Playlists**, if available: group series so new followers can binge them.
- **Link:** if the creator can't add a clickable link yet, point to "link in comments" or a short URL written in the bio.

Write 3 bio options and a name-field suggestion.

## 4. TikTok SEO

A growing share of TikTok views comes from search. Find what the audience searches for:
- the search bar's autocomplete and the "Others searched for" suggestions,
- the creator's own Search traffic terms in Analytics,
- TikTok Creator Search Insights (in TikTok Studio, where available).

Then put the **same keyword** in the first line of the caption, in the on-screen text in the first seconds, and in what the creator says out loud. TikTok can read all three. 3–5 specific hashtags help a little; they are not the strategy. For captions themselves, use `caption-and-hashtags`.

## 5. Best time to post and cadence

- The best time is **the creator's own**: in Analytics → Followers, look at the hours and days their followers are active. Post shortly before the peak. Generic "best times" charts are averages of other audiences, so use them only for new accounts, and say so.
- Timing matters much less than the video itself. A great video can take off days later.
- **Cadence:** pick what the creator can keep up for 3 months. For most people that's 3–5 videos a week, made in batches. Consistency matters more than volume, and daily posting that burns the creator out loses everything.
- Build **series** ("Part 1, 2, 3", recurring formats). They give people a reason to follow and make ideas easier to come up with.

## 6. Monetization

Read `references/monetization.md` and tell the creator which programs they meet the requirements for **now**, which ones are close, and what's missing. Programs and requirements vary by country and change often, so tell them to confirm in TikTok Studio → Monetization, which shows their real eligibility.

Point out the order that usually pays first for smaller creators: **brand deals and TikTok Shop affiliate** often earn more before the Creator Rewards Program does. Use `brand-pitch` and `tiktok-shop-affiliate`.

## 7. Output

```
## Diagnosis
[2–4 sentences: the main bottleneck, with the numbers that show it]

## Profile fixes
Name field: ...
Bio options: 1) ... 2) ... 3) ...
Pin: ...

## Search keywords to own
| Keyword | Where it came from | Video idea |
|---|---|---|

## Posting plan
Cadence: ... · Best window (from your analytics): ... · Series: ...

## Monetization
Eligible now: ... · Close: ... (missing: ...) · Next step: ...

## 30-day plan
Week 1: ... (one change only to test)
Week 2: ...
Week 3: ...
Week 4: review: compare % watched in full, shares per 1K views, follows per 1K views, Search share
```

Change **one thing at a time** so the creator can tell what worked. Never promise view or follower numbers.

## Common mistakes

- Check that tactics don't conflict with goals: if Creator Rewards is a goal, remember it needs videos over 1 minute, so don't tell them to cut everything to 30 seconds.
- Use the creator's own signals: many shares means making more 'send this to someone' content.

## With CreatorsJet (optional)

If brand deals are a goal and the CreatorsJet connector is available, offer to check that the TikTok account is linked to the creator's media kit (`social_list`) so brands see current numbers.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `video-hooks`: fix low retention in the first seconds
- `short-video-script`: script the videos in the plan
- `tiktok-trends`: adapt trends to the niche
- `tiktok-shop-affiliate`: earn from products
- `analytics-review`: a deeper look across platforms
