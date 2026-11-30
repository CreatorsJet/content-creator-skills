---
name: youtube-seo
description: "Optimises YouTube videos for search: target query, SEO title options, a ready-to-paste description with chapters and links, tags and hashtags, checked by a bundled metadata validator. Use when a creator asks about YouTube SEO, a youtube description generator, youtube tags generator, chapters or timestamps, keywords for a video, or why a video doesn't show up in search. For click-focused titles and thumbnails, see youtube-title-thumbnail."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.1.0"
---

# YouTube SEO

YouTube ranks search results mainly on **relevance** (does the metadata and the video itself match the query?) and **satisfaction** (do searchers click and keep watching?). Metadata only gets a video into consideration; the title and thumbnail have to win the click, and the video has to hold attention. Set that expectation with the creator: SEO helps search-driven videos (tutorials, reviews, "how to") much more than browse-driven ones (vlogs, challenges).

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

## 1. Find the target query

1. From the topic, list 5–10 ways a viewer would actually phrase it ("how to edit reels on iphone", "capcut tutorial for beginners").
2. Pick **one primary query** and 2–4 related ones. Prefer specific, intent-rich phrases over broad words ("budget travel japan 2 weeks" over "japan").
3. If you have web search, check what currently ranks for the primary query and note the gap this video can fill: newer, more specific, a better format, or a different angle. If you can't search, say the keyword choice is based on judgement and suggest the creator check YouTube's search autocomplete.

Don't invent search volumes. If the creator has YouTube Analytics, the **Research** tab and "Traffic source: YouTube search" terms are the best data available.

## 2. Title

Write 3 options that put the primary query (or a close natural variant) in the title, ideally near the start, while still reading as a title a person would click. If the `youtube-title-thumbnail` skill is available, use it for the curiosity and packaging side.

## 3. Description

Structure:
1. **First 1–2 lines** (shown before "…more" and in search): restate the promise using the primary query in natural language. No link spam here.
2. **2–4 sentence summary** with related queries worked in naturally. Write for people, not a keyword list; keyword stuffing can break YouTube's spam policies.
3. **Chapters** (see rules below).
4. **Resources and links:** products mentioned, related videos and playlists. Mark affiliate links as affiliate links.
5. **Disclosure** if the video is sponsored, gifted or contains affiliate links.
6. **Socials and contact:** a short block, including a business email or media kit link for brand deals.
7. **Hashtags** (optional): 1–3 relevant ones. The first three can show above the title.

Limits: description up to 5,000 characters. If a video has more than 60 hashtags, YouTube ignores all of them.

## 4. Chapters

- The first timestamp must be **0:00**.
- At least **3** timestamps, in ascending order.
- Each chapter at least **10 seconds** long.
- Name chapters with words people search for ("How to set up the tripod") rather than labels ("Part 2").
- If the creator gives a transcript, take real timestamps from it. Never invent timestamps; leave placeholders like `[mm:ss]` and say so.

## 5. Tags

YouTube says tags play a minimal role in discovery. They mainly help with common misspellings and variants. Give 5–15 tags: the primary query, its variants, misspellings and the brand/product name. All tags together must fit in **500 characters**.

## 6. Check before publishing

If you can run code, save the metadata as JSON and run the checker yourself (never ask the creator to run it, and don't mention it in the answer; just fix what it reports):

```bash
python scripts/check_metadata.py metadata.json
```

with `metadata.json` like:
```json
{"title": "...", "description": "...", "tags": ["...", "..."]}
```

It checks title length, description length, chapter rules, hashtag count and the tags' character total. If you can't run code, check the same rules by counting carefully.

## 7. Output

```
Primary query: ...      Related: ..., ...
Video type: search-driven / browse-driven

## Title options
1. ... (n chars)

## Description
[full ready-to-paste description]

## Tags
tag1, tag2, ...

## Checker result
[pass / fixes made]

## After publishing
- Pin a comment that adds value (a resource or question), not just "thanks".
- Add the video to a relevant playlist (playlists can rank too).
- After 7 days check: impressions from search, CTR, average view duration. Low CTR → fix title/thumbnail. Low retention → the intro doesn't match the query's intent.
```

## Shorts

Shorts get some search traffic too: put the query in the title, add 1–3 hashtags, and say the keyword out loud and show it on screen early, since YouTube can read both.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `youtube-title-thumbnail`: the click side of the title
- `video-repurposing`: get chapter timestamps from a transcript
- `analytics-review`: check search traffic after publishing
