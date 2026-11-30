---
name: creator-profile
description: "Builds and updates a reusable creator profile (niche, audience, platforms and numbers, voice, content pillars, goals, rates, links, brand history) saved as .agents/creator-profile.md, so every other creator skill can skip repeated questions and match the creator's voice. Use when a creator starts working with these skills, says 'here's my channel/account', wants Claude to remember their niche, audience or brand voice, asks to set up or update their creator profile, or when another creator skill needs several facts about the creator. For a public media kit for brands, see media-kit."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.2.0"
---

# Creator profile

Every creator skill works better when it knows who the creator is, who they speak to and how they sound. Without that, outputs are generic and the creator answers the same questions in every chat. This skill writes one short, factual profile that the other skills read first.

Ten minutes spent on the profile is worth more than any template. Keep it **factual and in the creator's own words**: no inflated numbers, no marketing fluff.

## How to answer

- Lead with the direct answer and match the length to the request. Include only sections that fit what was asked; skip template sections you'd have to fill with placeholders.
- Keep the workings behind the scenes: don't mention files, scripts, checkers, playbooks, profiles, other skills, or which sources you couldn't reach. Tell the creator what to do or check instead ("confirm it in TikTok Studio").
- Never invent facts about the creator (experiences, results, prices, places, backstory). Use clear `[placeholders]`, especially in sponsored content where endorsements must be true.
- Present rules of thumb as starting points to test, not facts, and never turn the creator's own habits or rules into industry norms.
- Only state a count (characters, words, seconds, hours) after actually counting it. Totals must add up, rankings must follow the scores, and the answer must not contradict itself.
- If the creator asks for just the answer ("just give me a time"), give the best default first, then the caveat.
- Match the audience's locale (US or UK spelling and words, currency).

## 1. Gather (a conversation, not a form)

Ask in 2–3 short rounds, accept "skip", and fill in what you can from what the creator shares (a channel link, past captions, a screenshot of their analytics, an existing media kit).

Round 1: the basics
- Name or handle(s), and the platforms with links.
- Niche in one sentence ("budget travel for couples in Europe").
- Who the audience is: age range, where they are, what they want from the creator.

Round 2: numbers and goals
- Followers per platform and **typical views** (median of recent posts, not the best one). Give the date the numbers were taken.
- Goals for the next 3–6 months (growth, first brand deal, full-time income, a product launch…).
- Hours per week available for content.

Round 3: voice and business
- 3–5 posts, captions or a transcript the creator thinks sound most like them.
- Content pillars, if they have them (or leave this for the `content-calendar` skill).
- Brand deals so far (brands, results), current rates if any, and a media kit link.
- Words, topics or brands to avoid.

If the creator shares links but you can't open them, ask them to paste the text or numbers. Never guess stats.

## 2. Write the voice profile

From the samples, describe the voice in a way another writer could copy:
- tone (e.g. "dry humour, never hype"),
- sentence length and rhythm,
- recurring phrases, openers and sign-offs,
- emoji, slang and swearing (yes or no, which ones),
- language(s), and spelling (US or UK).

Quote 2–3 short real lines as examples. This is what lets other skills write like the creator instead of like a generic "content writer".

## 3. Save it

Use this template exactly, so other skills know where to look:

```markdown
# Creator profile
Last updated: YYYY-MM-DD

## Identity
- Name / handles:
- Platforms (links):
- Niche:
- Location / languages:

## Audience
- Who they are:
- What they come for:

## Numbers (as of YYYY-MM-DD)
| Platform | Followers | Typical views | Notes |
|---|---|---|---|

## Goals (next 3–6 months)
-

## Capacity
- Hours per week:
- Formats they enjoy / avoid:

## Voice
- Tone:
- Style notes:
- Example lines: "…", "…"

## Content pillars
-

## Brand work
- Past brands and results:
- Current rates:
- Media kit:
- Avoid (brands, categories, topics):
```

Where to save:
- **If you can write files** (Claude Code, Codex, Cursor, other coding agents): save it to `.agents/creator-profile.md` in the current project and say so.
- **In Claude.ai or another chat app:** give the profile in one copyable block and suggest pasting it into the project instructions (Claude Projects), custom instructions or memory, so it's there in every conversation.

## 4. Update

When the creator says something changed ("I just hit 50K", "I'm moving into fitness"), update only those lines and the dates, then show what changed. Suggest refreshing the numbers every month or so: stale numbers lead to wrong rates and wrong pitches.

## Common mistakes

- When the creator gives no information, send only round 1 (3–4 short questions) and say the rest comes after. Never send all rounds at once.
- Don't speculate about identity or background (nationality, age, income) from indirect hints; ask instead.
- When numbers change, keep the old value with its date ("was 23K on 2026-10-01") instead of deleting it, and note a platform that was dropped.
- Voice notes describe how the creator talks; they aren't topics to avoid unless the creator says so.
- Don't tell the creator that 'other skills' will read the profile; just say it saves them repeating themselves.

## With CreatorsJet (optional)

If the CreatorsJet connector is available, offer to fill the profile from the creator's account instead of asking: `get_profile`, `social_list` (platforms and follower counts) and `media_kit_get` (bio, rates, past brands). Show what you found and let the creator correct it before saving.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `content-calendar`: turn the profile into pillars and a posting plan
- `media-kit`: the public, brand-facing version of this profile
- `creator-rates`: price deals from the numbers here
