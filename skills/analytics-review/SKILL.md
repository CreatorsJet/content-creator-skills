---
name: analytics-review
description: "Reviews a creator's analytics from YouTube Studio, Instagram Insights, TikTok analytics or any CSV export or screenshot, compares posts against the creator's own median rather than viral outliers, finds the patterns behind top and bottom performers (hooks, formats, topics, length, posting time), and ends with 3 concrete actions. Includes a bundled CSV summarizer. Use when a creator shares stats, asks about youtube analytics, instagram analytics, tiktok analytics, why views dropped, what content is working, which posts to make more of, or wants a monthly performance review. For planning the next month's posts, see content-calendar."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.1.0"
---

# Analytics review

The point of analytics is a decision: what to make more of, what to stop, and what to test. The usual mistakes are judging by views alone, comparing against one viral post, and finding "patterns" in five posts. Compare each post with the **creator's own typical results**, look at the metrics that show viewer satisfaction, and be honest when there isn't enough data.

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

## 1. Get the data

Best to worst:
1. **CSV export.** YouTube Studio → Analytics → Advanced mode → export. TikTok and Instagram exports vary, and third-party tools work too.
2. **Screenshots** of the analytics screens (overview plus individual posts).
3. Numbers typed in, ideally for the last 15–30 posts: views, likes, comments, shares/sends, saves, follows, watch time/retention, CTR (YouTube).

Also ask for the **period**, the **goal** (growth, brand deals, income) and anything unusual (a collab, a paid boost, a trend, a posting break).

Read numbers exactly as given. If a screenshot is unreadable or a metric is missing, say so. Don't fill gaps with estimates presented as data.

## 2. Summarize (CSV)

For a CSV, run the bundled script:

```bash
python scripts/summarize_posts.py posts.csv
```

It finds the usual columns (date, title, views, likes, comments, shares, saves, follows, watch time), prints medians, rates per 1,000 views, and the top and bottom 20% of posts by views and by engagement per view. Use `--metric shares` (or another column) to rank by a different metric. If the column names differ, it says which ones it found.

For screenshots or typed numbers, build the same table by hand.

## 3. Read the right metrics

See `references/metrics.md` for what matters most on each platform. In short:
- **Hold and retention**: did people watch? The first 3 seconds for short-form; average percentage viewed and the retention curve for YouTube.
- **Shares/sends and saves per view**: the strongest signals that content was worth passing on or keeping.
- **Follows per 1,000 views**: does this content turn viewers into an audience?
- **CTR (YouTube)**: the packaging. Read it together with retention.
- Likes count the least.

Compare each post with the **creator's median**, not the average (one viral post distorts the average) and not other creators.

## 4. Find patterns

Group the top 20% and bottom 20% and look for differences the creator controls:
- topic or pillar, format (talking head, tutorial, story, list…), hook type, length, first frame,
- posting day and time (only if there are enough posts per slot),
- series vs one-off, trend vs original, collab vs solo.

State each pattern with its evidence ("4 of the top 5 are tutorials under 30s; 0 of the bottom 5 are"). With fewer than ~15 posts, call findings **signals to test**, not conclusions. A difference of 1–2 posts is noise.

Check the outside factors too: a viral post can drag the following posts' averages down, and seasonality, platform changes or a posting break can all explain drops. Don't blame "the algorithm" without evidence.

## 5. Output

```
## Snapshot ([period], [n] posts)
Median views … · shares/1K … · saves/1K … · follows/1K … · [retention/CTR]

## What's working
1. [pattern] — evidence: …
2. …

## What's not
1. …

## 3 actions for the next [2–4 weeks]
1. Make more: …
2. Stop or change: …
3. Test: … (how to measure it: …)

## Data notes
[gaps, small samples, outliers left out]
```

Keep the actions concrete ("turn the 3 best tutorials into a weekly Tuesday series"), not general ("post more consistently").

## Common mistakes

- Before calling a post an outlier or saying its rates are 'normal', compute its per-1,000-view rates and compare them with the median. The summarize_posts.py output already has them.
- Name confounders when comparing posts: video length for % viewed, traffic source (search vs browse) for CTR.

## With CreatorsJet (optional)

If the CreatorsJet connector is available, the review can include how brands interact with the creator's media kit and link-in-bio: `analytics_get_views` for views over time and `analytics_get_breakdown` for traffic sources. These measure the kit and link pages, not social posts, so keep them separate in the report.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `content-calendar`: turn the actions into next month's plan
- `video-hooks`: fix hooks when the first 3 seconds lose viewers
- `youtube-title-thumbnail`: fix packaging when CTR is the problem
- `creator-rates`: use typical views (not followers) to price deals
