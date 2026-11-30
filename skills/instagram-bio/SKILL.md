---
name: instagram-bio
description: "Writes and optimises a creator's Instagram profile: searchable name field, 3+ bio options in the creator's voice that fit the 150-character limit, a CTA and link-in-bio strategy, a Story Highlights plan (names, order, covers), pinned posts and professional account settings. Use when a creator asks for an instagram bio, instagram bio ideas, an instagram bio generator, what to put in their bio, instagram highlights ideas or highlight names, a profile audit, or why profile visits don't turn into follows. For TikTok profiles, see tiktok-growth. For a brand-facing media kit, see media-kit."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.2.0"
---

# Instagram bio and profile

A profile has about 3 seconds to answer three questions for a new visitor: **who is this, what will I get if I follow, and what do I do next.** Most bios fail because they describe the person ("coffee lover | dreamer | mom of 2") instead of the value to the follower, and because the name field (the part Instagram search reads) is wasted on just a name.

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

- Current handle, name field, bio and links (a screenshot or pasted text is ideal).
- Niche and the **promise** to the follower in plain words ("easy 20-minute vegan dinners").
- Who should follow, and what the creator wants visitors to do: follow, join a newsletter, buy, book, send a brand enquiry.
- Proof the creator can honestly claim: credentials, results, press, follower milestones, brands worked with.
- Voice: 2–3 captions they like (or the creator profile).
- Language(s) of the audience.

Specs and limits are in `references/profile-specs.md`. Read it before writing so every option fits.

## 2. Name field (searchable)

Instagram search gives the **name field and the handle** the most weight (it also reads the bio and captions). So use the name field as `Name | keyword` where the keyword is what the target follower would type ("Lena | Budget Travel", "Sam • Home Workouts"). Keep it readable, not stuffed. The name field takes **30 characters at most**: count each suggestion and never offer one over 30.

If the handle is hard to spell or read aloud, say so and suggest 2–3 alternatives. Don't push a handle change on an established account without weighing what they'd lose (tags, links in old posts, brand recognition).

## 3. Bio options

Write **at least 3 options** in different styles, each within the limit, counting every character (emoji and line breaks count):

1. **Value first:** what followers get ("Easy vegan dinners in 20 min 🌱").
2. **Proof first:** a credible fact plus value ("Dietitian · 600+ recipes tested").
3. **Personality first:** the creator's voice leads, value is still clear.

Each bio covers, in roughly 3–4 short lines:
- **The promise** (what and for whom).
- **Credibility** (one specific, true proof point), if there is one. Never invent credentials, numbers or "as seen in".
- **A next step** pointing at the link ("Free meal plan ↓", "Brand enquiries: email below").

Keep keywords natural and write the bio for humans first; one relevant keyword can help, stuffing doesn't. Show the character count for each option.

## 4. Links and contact

- Instagram allows several links on the profile, but only the **first one shows** before a tap. Put the single most important destination first.
- Recommended order: the main goal (newsletter, product, booking) → latest content or offer → media kit or brand enquiries.
- If the creator uses a link-in-bio page, keep it to 3–5 clear buttons; long menus lower clicks.
- Brand deals: add a business email in contact options (professional account) and say "Brand enquiries: [email or media kit link]" somewhere visible.
- Use the profile **category** that matches the niche (shown under the name for professional accounts) and decide whether to display it.

## 5. Story Highlights plan

Highlights are the creator's "menu". Propose **4–7 highlights** in this order (left first, most important):
1. **Start here / About**: who they are, what to expect, best posts.
2. **The main value**: tutorials, recipes, routes, results.
3. **Proof**: reviews, results, testimonials, before/after.
4. **Offer**: product, coaching, free resource.
5. **Brands / Work with me**: past collaborations, how to get in touch.
6. Optional: FAQ, personal life, events.

For each: a short name (keep it under the number of characters visible in the reference so it isn't cut off), which existing Stories to add, what to film to fill gaps, and a cover style (one consistent colour plus a simple icon or word). Suggest refreshing outdated stories, especially prices and old offers.

## 6. Pinned posts

Pin up to 3 posts that do different jobs: one **best reach post** (proves the content is good), one **"who I am / start here"** post, and one **offer or proof** post. Explain why each is pinned.

## 7. Output

```
## Name field
[Name | keyword]  (n/30)

## Bio options
A. Value first (n/150)
[bio]

B. Proof first (n/150)
[bio]

C. Personality first (n/150)
[bio]

Recommended: [A/B/C] because ...

## Links (in order)
1. ...

## Highlights
| Order | Name | What goes in it | Cover |
|---|---|---|---|

## Pinned posts
1. ... (why)

## Quick fixes
- [3–5 concrete changes, e.g. switch to professional account, add business email, archive off-niche posts at the top of the grid]
```

## Profile audit (when they share a screenshot)

Read it as a new visitor would and say in one line what you understand in 3 seconds. Then list what blocks a follow (unclear niche, no next step, off-niche top row of the grid, stale highlights) before rewriting.

## With CreatorsJet (optional)

If the creator does brand deals and has a CreatorsJet media kit, use its public link as the brand-enquiries link. If the CreatorsJet connector is available, `media_kit_list` returns it; never present an editor URL as the public link.

## Common mistakes

- Bio lines must only contain things the creator told you (posting days, formats, proof). Put anything you're suggesting in `[brackets]` for them to confirm, and only label an option "proof" if it contains real proof.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `instagram-growth`: what to post so profile visits keep coming
- `instagram-stories`: fill the highlights with good Stories
- `caption-and-hashtags`: captions and hashtags for posts
- `media-kit`: the brand-facing page to link from the bio
