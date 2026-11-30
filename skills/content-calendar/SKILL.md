---
name: content-calendar
description: "Builds content pillars and a realistic content calendar a creator can batch-produce: pillars, cadence based on the hours they really have, dated post slots with hooks, a filming batch plan, and a CSV for Notion, Google Sheets or Airtable. Use when a creator asks for a content calendar or content calendar template, a content plan, posting schedule, content pillars, content ideas for the month, or what to post. For ideas for one YouTube video, see youtube-video-ideas."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.2.0"
---

# Content pillars and calendar

Most creators don't fail from a lack of ideas. They fail from inconsistency and burnout. A good calendar is **sustainable first**: it fits the time the creator really has and groups filming into batches. A plan that's too ambitious is worse than no plan.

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

## 1. Inputs (ask in one message, accept partial answers)

- Niche and who the audience is.
- Platforms and current posting frequency.
- **Hours per week they can actually spend** on content. This is the constraint that matters most.
- Goals for the period: growth, brand deals, launching a product, an event.
- What has worked before: 3–5 best posts, or "no idea".
- Dates that matter: launches, holidays, seasonal moments in the niche, sponsored deliverables already booked.
- Period: 2 weeks, a month, or a quarter.

## 2. Content pillars

Define **3–5 pillars**, the repeatable themes the creator is known for. For each pillar:
- name and one-line purpose (what the audience gets out of it),
- the job it does: **reach** (shareable, broad), **trust** (depth, expertise, story) or **conversion** (product, offer, brand-friendly),
- 2–3 repeatable **series formats** ("Sunday reset", "$50 vs $500", "Myth Monday"). Series lower the effort of coming up with ideas and build a habit in the audience,
- why it fits this creator (their real expertise or life, not just "trending").

A healthy mix is roughly 40% reach, 40% trust, 20% conversion. Adjust it to the goals and say why.

If the creator plans brand deals, check that at least one pillar is naturally **brand-friendly** (product use, routines, reviews). That's where sponsors will fit.

## 3. Cadence

Turn the weekly hours into a realistic output. Rough production costs, which you should adjust once the creator tells you their real times:
- quick talking-head Reel/TikTok: 30–60 min
- edited short with B-roll: 1.5–3 h
- carousel: 1–2 h
- long YouTube video: 8–20 h

Recommend the cadence the hours allow, with **one** core format and the rest repurposed from it (long video → 3–5 shorts plus a carousel). Consistency over volume: 3 posts a week for 12 weeks beats 2 weeks of daily posting.

## 4. The calendar

One row per post:

| Date | Day | Platform | Pillar | Format | Working title / hook | Key message | CTA | Status |
|---|---|---|---|---|---|---|---|---|

- Write a real hook for each slot, not "post about skincare".
- Spread pillars so no pillar disappears for more than a week.
- Mark booked sponsored deliverables and keep organic posts around them.
- Leave **1 open slot a week** for trends and things that come up.

Then a **batch plan**: group the slots into 1–2 filming sessions and 1 editing session a week (what to film together because it needs the same setup, outfit or location).

## 5. Output files

Show the calendar as a table in chat. Also offer a **CSV** with the same columns (UTF-8, ISO dates `YYYY-MM-DD`) that imports into Notion, Google Sheets or Airtable, and write it to a file if you can create files. If a Notion or Google Sheets connector is available and the user wants it, create it there instead.

## 6. Review rhythm

End with a short monthly review routine: which pillar performed best (by saves, shares and follows, not just views), what to cut, and which new series to test. Suggest coming back with the numbers next month to rebuild the calendar.

## Common mistakes

- Keep the chat answer compact: pillars, the calendar table in date order (open slots included in order) and the batch plan. Offer the hours breakdown, CSV and review routine as next steps unless asked, and keep the CSV identical to the table.
- The weekly post count in the calendar must match the cadence you recommend, and hour estimates must add up to the total you state.
- List your assumptions in one line (currency, time zone, start date) when you make them.
- Tie the plan to the creator's stated goal. If the goal is a first sponsor, include sponsor-readiness steps (media kit, business email, a short brand list, first pitches).

## With CreatorsJet (optional)

If the CreatorsJet connector is available and brand deals are a goal, offer to check that the creator's media kit reflects their pillars and best recent posts.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `creator-profile`: niche, audience and goals the calendar builds on
- `video-repurposing`: fill slots from one long video
- `analytics-review`: decide what to keep next month
