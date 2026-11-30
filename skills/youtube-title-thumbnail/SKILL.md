---
name: youtube-title-thumbnail
description: "Creates and critiques YouTube title and thumbnail packages that earn clicks without clickbait: angles, 10+ titles, matched thumbnail concepts and an A/B test plan, plus diagnosis from CTR and retention. Use when a creator asks for YouTube title ideas, a youtube title generator, thumbnail ideas, packaging, better CTR, feedback on a title or thumbnail, or asks why a video isn't getting views. For search keywords, descriptions and tags, see youtube-seo."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.1.0"
---

# YouTube title + thumbnail

Title and thumbnail work as **one package**. The thumbnail grabs attention, the title adds context, and neither should repeat the other. Click-through rate is earned when the package makes a clear, specific promise and the video keeps it. A package that over-promises gets clicks, then early drop-off, and YouTube stops recommending the video.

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

## 1. Understand the video

You need:
- the topic and the single most interesting thing in the video (a result, a number, a twist, a stake),
- who it's for,
- channel context: niche, size, and 2–3 recent titles that did well and badly (if available).

If the creator only gives a topic, ask: "What's the moment in this video people would tell a friend about?" That moment is usually the package.

## 2. Find the angle

Write down 3–5 angles before writing any titles. Common angles:
- **Outcome:** "I grew from 0 to 10K in 90 days"
- **Curiosity gap:** something unexpected, with the explanation withheld
- **Stakes or challenge:** money, time, risk ("I lived on $10 a day for a week")
- **Negative or warning:** "Stop doing X"
- **Comparison:** "$20 vs $2,000 camera"
- **Authority or proof:** "I tested 12 hooks with 1M views of data"
- **Identity:** "If you're a beginner photographer, watch this"

Pick the 2–3 that are true to the video and strongest.

## 3. Write titles

For each strong angle, write 3–4 titles (10–12 in total), then shortlist the best 3.

Rules (explain trade-offs to the user, don't just apply them):
- **Front-load the hook in the first ~50 characters.** YouTube allows 100 characters, but long titles get cut off, especially on mobile.
- Use **specific numbers and concrete nouns** ("$347" beats "a lot of money").
- Use one emotional or curiosity element, not three.
- Keep it **honest**: the video must deliver what the title says within the first minute.
- Avoid ALL CAPS titles. One capitalised word for emphasis is fine.
- Put search keywords in naturally if the video is search-driven (tutorials, reviews). For browse-driven videos (stories, challenges), curiosity matters more than keywords. Say which type this video is.

## 4. Thumbnail concepts

For each shortlisted title, write a matching thumbnail concept:
- **One focal point.** A face with a clear emotion, or a single object or result. It has to read at phone size (about the size of a stamp).
- **3 words of text or fewer**, and only if they add something the title doesn't say. Never repeat the title.
- **Contrast:** the subject stands out from the background, and the colours differ from what's usual in the niche.
- **Show the promise:** before/after, the result, the conflict, or the "what is that?" object.
- Spec: 16:9, 1280×720 recommended (640 px wide minimum). Check YouTube Studio for the current file-size limit.

Describe each concept so a designer or the creator can shoot it: composition, expression or pose, text, colours, and what's in the background.

## 5. Output

```
## Video type: [search-driven | browse-driven] — [one-line why]

### Package A (recommended)
Title: ...  ([n] chars)
Thumbnail: [composition] · Text: "..." · Colours: ... · Why it works: ...

### Package B
...

### Package C
...

### Other titles considered
- ...
```

Then suggest a test: YouTube Studio's **Test & Compare** can test up to 3 thumbnails (and titles where available). Recommend testing packages that differ in **angle**, not just colour.

## 6. Critiquing an existing package

When the user shares a title or thumbnail:
1. Say what someone scrolling understands in 1 second.
2. Check whether the title and thumbnail repeat each other.
3. Check whether the promise matches the video.
4. Give 3 concrete rewrites, not general advice.

If they share CTR or retention numbers, read them together: high CTR with low retention means the package over-promises; low CTR with good retention means the package undersells a good video.

## Common mistakes

- Thumbnail text must not repeat words from its paired title.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `youtube-seo`: search keywords, description and tags
- `youtube-script`: make the first 30 seconds deliver the promise
- `analytics-review`: read CTR and retention over time
