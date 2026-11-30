---
name: video-hooks
description: "Writes, scores and rewrites video hooks, the first 1–3 seconds of a TikTok, Reel or Short or the first 30 seconds of a YouTube video, as complete packages: the spoken line, on-screen text and first-frame visual, drawn from a library of proven hook types. Use when a creator asks for hooks, viral hooks, a hook generator, tiktok hooks, hooks for reels, a better opening line, why viewers swipe away in the first seconds, or wants a weak hook fixed. For YouTube titles and thumbnails, see youtube-title-thumbnail. For the full script after the hook, see short-video-script or youtube-script."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.2.0"
---

# Video hooks

A hook isn't only a sentence. Viewers decide in about a second from **what they see, read and hear at the same time**, so a strong hook lines up three layers: the first frame (visual), the on-screen text and the spoken line. The most common mistake is a hook that promises something the video doesn't deliver. It gets the view, then the swipe, and the platform shows the video to fewer people.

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

## 1. Find the payoff first

You can't write a hook without knowing what it pays off. Get:
- **What the video delivers**: the result, tip, reveal, story ending or opinion. If the creator only has a topic, ask for the single most surprising or useful thing in the video.
- **Format**: short video (TikTok, Reels, Shorts) or long-form YouTube.
- **Who it's for**: the specific viewer, which decides the words to use.
- **Style**: talking head, voiceover, faceless or text-only, and the creator's voice if there's a profile.

The best hooks come from the most interesting moment of the video, moved to the front.

## 2. Generate

Read `references/hook-types.md`. Write **10 hook packages** across at least 5 different types. Each package:

```
[Type] Spoken: "…"
On-screen text: "…" (5–8 words, readable in 1 second)
First frame: [what's on screen at 0:00: the result, the problem, a movement, the creator mid-action]
```

Rules that make hooks work:
- **Start in the middle.** No "hey guys", no name, no "so today I want to…". The first word carries meaning.
- **Specific beats vague.** "I paid off €14,200 in 11 months" beats "how I paid off my debt".
- **One idea**, short enough to say in about 2 seconds for short-form.
- **Text and speech should reinforce each other, not repeat each other.** Many viewers watch muted, so the text alone must make sense.
- **Visual change by second 1–2**: movement, a cut, or the payoff shown early.
- **Honest.** The video must deliver in the first part of what's left. Don't fake urgency, fake controversy or fake results.
- For **long-form YouTube**, the hook is the first 15–30 seconds and must confirm the title and thumbnail promise. Write a 3–4 line opening rather than one line.

## 3. Score and pick

Score each package from 1 to 5 on:
- **Stop power**: would it stop a scroll in this niche?
- **Clarity**: does the viewer understand what they'll get within 2 seconds?
- **Payoff match**: does the video deliver exactly this?
- **Fit**: does it sound like the creator?

Show the top 3 with their scores and one line on why each works, then the full list. Recommend testing the top 2 against each other on two similar posts, or as trial or alternate versions where the platform offers that.

## 4. Rewriting a weak hook

When the creator shares a hook (or the first lines of a script):
1. Say what's weak, using the four scores above.
2. Show what the viewer sees and hears in second 1.
3. Give 3 rewrites using different hook types, keeping the same payoff.

If they share retention data showing a big drop in the first 3 seconds, the hook or the first frame is the problem. If the drop comes later, the hook probably over-promised or the middle drags. Say which.

## 5. Output

```
Payoff: [one sentence]

## Top 3
1. [Type] — score 18/20
   Spoken: "…"
   Text: "…"
   First frame: …
   Why: …

## All 10
| # | Type | Spoken | On-screen text | First frame | Score |
```

## Common mistakes

- Use the creator's numbers exactly as given ("under €2" stays "under €2"); don't derive new specific figures. Keep the creator-facing output short: the top 3 with one line each on why, then the rest only if asked.
- Show each hook's score per criterion (stop power, clarity, payoff match, fit), rank strictly by total, and make the top picks the highest scores.
- Never put a number, price or result in a hook that the creator didn't give; use `[placeholder]` and say what to fill in.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `short-video-script`: build the full script from the chosen hook
- `youtube-script`: long-form intro and structure
- `youtube-title-thumbnail`: the click before the hook
- `analytics-review`: check 3-second hold and retention afterwards
