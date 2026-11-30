---
name: instagram-carousel
description: "Writes Instagram carousels slide by slide: a hook slide that stops the scroll, value slides with one idea each, and a CTA slide, plus the format choice (list, tutorial, myth vs fact, before/after, story, framework), design notes for Canva or Figma, and alt text. Also works for LinkedIn document carousels. Use when a creator asks for an instagram carousel, carousel ideas, an instagram carousel template, carousel slides or copy, a swipe post, an educational post, or wants to turn a video, blog post or thread into a carousel. For the caption under the post, see caption-and-hashtags. For photo-dump posts with no copy, no skill is needed."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.1.0"
---

# Instagram carousel

Carousels earn reach because every swipe is time spent and good ones get **saved and sent**, which are among the signals Instagram says matter most. A carousel fails when slide 1 is a title instead of a hook, when slides are walls of text, or when the "value" is generic advice anyone could write. Each slide should earn the next swipe.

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

- Topic and the **one takeaway** a reader should leave with.
- Who it's for (beginner or advanced).
- Source material, if any: a video transcript, blog post, notes, data. Use the creator's own examples and words.
- Goal: saves (reference content), sends (relatable or useful to a friend), comments (opinion), or clicks (offer).
- Brand look: colours, fonts, existing template. If none, propose a simple one.

Slide count limits and sizes are in `references/carousel-specs.md`.

## 2. Pick a format

Choose the one that fits the takeaway and say why in one line:

| Format | Best for | Structure |
|---|---|---|
| **List** | quick wins, tools, mistakes | hook → 1 item per slide → recap → CTA |
| **Tutorial** | how-to, step by step | hook (result) → steps → common mistake → CTA |
| **Myth vs fact** | contrarian authority | hook → myth/fact pairs → the real rule → CTA |
| **Before/after** | transformations, edits, design | hook → before → what changed (steps) → after → CTA |
| **Story** | lessons, personal journey | hook (stakes) → setup → turning point → lesson → CTA |
| **Framework** | expertise, a named method | hook → the framework diagram → each part → example → CTA |
| **Data / comparison** | research, prices, tests | hook (surprising number) → findings → what it means → CTA |

**Default length: 7–10 slides.** Long enough to deliver, short enough to finish. Go longer only for genuinely step-by-step content.

## 3. Write the slides

**Slide 1 (the hook)** carries most of the result:
- a specific promise or a tension: "7 hooks that got me 1M views (steal #4)", "You're editing Reels in the wrong order",
- max ~12 words in big type, plus an optional small subline,
- a visual reason to swipe (an arrow, "swipe →", or a cut-off element that continues on slide 2).
Offer **3 hook options**.

**Slide 2** re-hooks and sets up: why this matters or what most people get wrong. Don't spend it on "Hi I'm…".

**Value slides:** one idea per slide, a bold headline of ~8 words and at most ~30 words of support. Use concrete examples, numbers, screenshots or mini-visuals rather than abstract advice. Number the slides in list formats so readers know their progress.

**Recap slide** (optional for longer carousels): the whole thing on one screenshot-able slide. This drives saves.

**Last slide (CTA):** one action that matches the goal: "Save this for your next edit", "Send this to the friend who…", "Comment GUIDE for the template" (only if the creator will really send it). Add a follow line with the creator's promise.

Never invent stats, quotes or results. If the source material doesn't have a number, write the claim without one or leave a `[verify]` placeholder.

## 4. Design notes

Give the creator something they can build in Canva or Figma in 30 minutes:
- size and ratio (see the reference; 4:5 portrait shows biggest in the feed),
- one font pair, 2–3 colours, high contrast; big text that reads on a phone,
- consistent layout: headline position, slide number, handle in a corner,
- visual for each slide (photo, screenshot, icon, chart) described in one line,
- keep text away from the edges since the profile grid crops to 3:4.

## 5. Output

```
Format: [name] · Slides: [n] · Goal: [saves/sends/comments/clicks]

## Hook options (slide 1)
1. ...
2. ...
3. ...

## Slides
| # | Headline (big text) | Supporting text | Visual |
|---|---|---|---|
| 1 | ... | ... | ... |

## Design
[size, fonts, colours, layout rules]

## Alt text
[1–2 sentences describing the carousel for screen readers]

## Caption
[One-line direction; use the caption-and-hashtags skill for the full caption and hashtags.]
```

## Repurposing

When turning a video or thread into a carousel, keep the creator's best line as the hook, cut anything that needs audio or motion to make sense, and add a final slide pointing to the full video.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `caption-and-hashtags`: the caption, hashtags and disclosure
- `video-repurposing`: get carousel material from a long video
- `instagram-growth`: where carousels fit in the posting mix
- `video-hooks`: more hook angles for slide 1
