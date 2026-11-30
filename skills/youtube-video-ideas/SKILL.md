---
name: youtube-video-ideas
description: "Generates YouTube video ideas grounded in real demand instead of brainstorming in a vacuum: mines the creator's own top videos and comments, competitor outlier videos, YouTube autocomplete and community questions, scores each idea on demand, fit, packaging potential and effort, and returns a ranked idea bank with a title and thumbnail seed for each. Use when a creator asks for YouTube video ideas, youtube shorts ideas, what to film next, content ideas for their channel, how to find video topics, or has run out of ideas. For a whole new channel concept, see youtube-channel-launch. For a monthly posting plan across platforms, see content-calendar."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.2.0"
---

# YouTube video ideas

The best ideas aren't brainstormed. They're **found**: in what already works on the creator's channel, in videos that beat their channel's usual views, and in the exact questions viewers ask. A good idea bank lists ideas that are proven to have demand, that fit the creator, and that already have a clear title and thumbnail. The common mistakes are listing generic topics ("morning routine") and inventing search volumes to make ideas look validated.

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

- Channel niche and target viewer.
- Long-form, Shorts or both, and how many ideas they want (default: 20 long-form, or 30 Shorts).
- **Their own data, if they have it:** top 10 videos by views and by views per impression, and the search terms from YouTube Analytics (Reach → traffic source YouTube search; Research tab). A screenshot or CSV export is fine.
- 3–5 channels they see as peers (similar size or a bit bigger) or competitors.
- Anything to avoid (topics, formats, brands).

If they have none of this, still work, but say that the ideas are less validated and suggest the 10-minute research below.

## 2. Mine the sources

Use as many of these as you can reach. With web access, search directly; without it, give the creator a short checklist and ask them to paste what they find.

1. **Their own winners:** what do their top videos have in common (topic, format, angle, length)? Do the same again, a follow-up, a part 2, or the same format on a new topic. This is the most reliable source.
2. **Outliers:** videos on peer channels with views **far above that channel's usual level** (roughly 3× or more of their median). They show the topic or packaging was in demand, not just the channel. Note the angle, not just the topic.
3. **Search demand:** YouTube autocomplete for the niche's core terms (type the term and note the suggestions, then try "how to [term]", "[term] for beginners", "[term] vs", "best [term]"). Autocomplete shows what people search; it doesn't give volumes.
4. **Viewer questions:** comments on the creator's and peers' videos, Reddit and forum threads, Quora, and questions people ask in DMs. Recurring questions make strong search videos.
5. **Timing:** seasonal moments, product launches, news in the niche, and trends worth adapting to the creator's angle.

Never invent search volumes or view counts. Describe each idea's evidence in words ("3 peer channels had outliers on this topic", "autocomplete suggests 'for beginners'", "asked in 12 comments on your last video").

## 3. Score each idea

Score each from 1 to 5:
- **Demand:** the evidence above (5 = several independent signals).
- **Fit:** the creator's expertise, access and audience (5 = only this creator could make it this way).
- **Packaging:** can it be a strong title and thumbnail? (5 = obvious, curiosity-driving package).
- **Effort:** the inverse of production cost (5 = film this week with what they have).

Rank by Demand + Fit + Packaging, with Effort as the tiebreaker. Mark each idea **Search** (people look for it, long tail value) or **Browse** (gets recommended, depends on packaging). A healthy bank mixes both.

## 4. Turn topics into video ideas

A topic isn't an idea. An idea has an angle and a promise:
- Topic: "budget travel Japan" → Idea: "I spent 14 days in Japan for $1,200 — exact costs".
- Use proven formats: tested/tried it, X vs Y, beginner mistakes, best X for Y, how I [result] in [time], what I'd do differently, ranking, myth vs fact, challenge with stakes.

For Shorts ideas: one idea per Short, a visual hook in the first second, and preferably a series format the creator can repeat ("Rating every … in 30 seconds").

## 5. Output

```
## Idea bank — [channel] · [date]

| # | Idea (working title) | Type | Evidence | D | F | P | E | Thumbnail seed |
|---|---|---|---|---|---|---|---|---|
| 1 | ... | Search | ... | 5 | 4 | 4 | 3 | [focal subject + 2–3 word text] |

## Top 3 to film next
1. ... — why now

## Series to try
- ...
```

Also offer the bank as a CSV for Notion or Google Sheets.

## Common mistakes

- Don't list which sources you used or couldn't reach, or comment on how many ideas you gave. If the ideas would be stronger with their analytics, ask for it in one line at the end.
- Sort the idea table by score, and make the top picks the highest-scored ideas. For each idea or batch, say how to validate it (search autocomplete, the Research tab, outlier videos, comments).

## With CreatorsJet (optional)

If the creator wants brand deals, flag ideas with a natural sponsor fit (a product in use, a review, a comparison). These are easier to sell to brands. If the CreatorsJet connector is available, `sponsor_search_brands` can suggest brands for those ideas on plans that include the sponsor directory.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `youtube-title-thumbnail`: turn the top ideas into full packages
- `youtube-script`: script the chosen idea
- `youtube-seo`: optimise search ideas for publishing
- `short-video-script`: script Shorts ideas
- `youtube-channel-launch`: when the creator needs a channel concept, not just ideas
