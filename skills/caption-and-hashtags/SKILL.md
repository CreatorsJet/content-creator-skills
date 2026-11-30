---
name: caption-and-hashtags
description: "Writes platform-native captions and picks hashtags for Instagram, TikTok, YouTube Shorts, LinkedIn, X, Threads, Facebook and Pinterest: hook line, search keywords, one CTA, correct #ad disclosure and alt text. Use when a creator asks for a caption, caption ideas, an instagram caption generator, hashtags or a hashtag generator, a post description, alt text, or wants one post's text adapted for several platforms. For the video script itself, see short-video-script."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.2.0"
---

# Caption and hashtags

A caption has three jobs: **stop the scroll** (first line), **help search** (keywords the platform can read), and **drive one action** (save, comment, share, follow, click). Hashtags are now a minor discovery signal on most platforms; keywords in the caption, on-screen text and spoken audio matter more. Tell the creator this when they ask for "30 hashtags".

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

- What the post is (format: Reel, carousel, photo, TikTok, Short, text post) and what it shows or says. A transcript, the on-screen text or the image is ideal.
- Platform(s).
- Goal: reach, saves, comments, link clicks, sales, or a brand deliverable.
- Creator voice: 2–3 past captions they liked, if possible.
- Is it **sponsored, gifted or affiliate**? (If unknown and a brand is mentioned, ask.)

## 2. Write

Read `references/platforms.md` for the limits and norms of each target platform. Then for each platform:

1. **Hook line.** It's the only part visible before "more" (about 125 characters on Instagram, about 210 on LinkedIn). Make it specific, use tension or a benefit, and don't start with "In this video".
2. **Body.** Add value the visual doesn't give (the steps, the backstory, the "why"). Use line breaks for skimming. Match the platform's length norm.
3. **Keywords.** Work in 1–3 phrases people would search for ("easy high protein breakfast") in natural sentences. This is the main lever for TikTok and Instagram search.
4. **CTA.** One clear ask that fits the goal ("Save this for your next trip", "Comment 'GUIDE' and I'll send it"). Only use comment-keyword CTAs if the creator really sends the thing, manually or with a DM automation.
5. **Hashtags.** 3–5 that are specific: one broad niche tag, 2–3 specific topic tags, optionally one community or branded tag. Skip banned, spammy or irrelevant trending tags.

Give **2–3 caption variants** of different styles (short and punchy, story, value list) unless the user asks for one.

## 3. Sponsored, gifted and affiliate posts

Disclosure is the creator's legal responsibility in most countries (FTC in the US, ASA/CAP in the UK, ARPP and the 2023 influencer law in France, and similar rules elsewhere):
- Put the disclosure **at the start of the caption** or in the hook line, not hidden after "more" or among the hashtags. Use "#ad" / "Ad" / "Paid partnership with @brand"; for gifted posts, "Gifted by @brand".
- **Also turn on the platform's paid-partnership label** (Instagram/Facebook "Paid partnership", TikTok "Content disclosure", YouTube "includes paid promotion"). The label alone may not be enough in every country, so keep the text disclosure too.
- Mark affiliate links as affiliate links.
- Check the brand brief for required tags, @mentions, links or wording, and include them exactly.

This is general guidance, not legal advice. When the creator is unsure about a specific country's rules, say so.

## 4. Alt text

For image posts, offer alt text: 1–2 sentences describing what's in the image for someone who can't see it. No hashtags, and don't start with "image of".

## 5. Output

```
### Instagram — variant 1 (recommended)
[caption]

Hashtags: #... #... #...
Alt text: ...
Characters: n / 2,200

### TikTok — variant 1
...
```

When adapting one post for several platforms, rewrite each one for the platform rather than pasting the same text with different hashtags.

## Common mistakes

- Each caption variant gets exactly one call to action. In first-person captions, put trip details, results or experiences the creator didn't give in `[brackets]`.
- If the creator asks for 30 hashtags, don't list 30. Explain the current limit and give the best 3–5.

## With CreatorsJet (optional)

If the CreatorsJet connector is available and the post is a brand deliverable, offer to add it to the creator's media kit portfolio or the campaign once it's live.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `short-video-script`: the script the caption goes with
- `video-hooks`: stronger first lines
- `content-calendar`: plan the posts
