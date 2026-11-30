---
name: brand-pitch
description: "Helps creators land brand deals: shortlists brands that fit, names the right contact role, and writes personalised pitch emails, DMs, follow-ups and replies to inbound requests, including scam checks. Use when a creator asks how to get brand deals or sponsors, how to pitch brands, for a brand pitch email or outreach template, which brands to contact, how to follow up, or how to answer a brand that reached out. For pricing, see creator-rates. For UGC (no posting), see ugc-creator."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.1.0"
---

# Brand pitch

Brands say yes to pitches that are **about the brand**, short, specific and backed by proof. The most common creator mistakes are pitching brands that don't fit their audience, sending a generic "I love your brand, let's collab!", and leading with follower count instead of an idea.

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

## 1. Understand the creator (once per conversation)

- Niche, platforms, follower counts and typical views or engagement (approximate is fine, never inflate).
- Audience: who they are (age, location, interests) and what they trust the creator for.
- Proof: past brand work, results (sales, codes used, clicks, saves), standout posts.
- A media kit link if they have one.
- Path: **influencer** (posts on their own channels) or **UGC** (content for the brand's channels, follower count doesn't matter). The pitch differs.

## 2. Shortlist brands

Good-fit brands are ones that:
- the creator **already uses** or has featured organically (the strongest pitches by far),
- sell to the creator's audience at a price that audience can afford,
- **already work with creators** of a similar size (check the brand's tagged posts, #ad posts, or YouTube sponsors in the niche),
- are the right size: big brands often go through agencies, while small and mid-size DTC brands answer creators directly more often.

Give 10–20 brands grouped by fit, each with a one-line **reason** grounded in what the creator told you. If you can browse the web, check that the brand works with creators. Don't claim a brand has a budget or "is looking for creators" without evidence.

## 3. Find the right contact

Suggest the role, not a made-up address: influencer marketing manager, creator partnerships, social media manager or brand marketing manager. Small brands often have a founder or a partnerships@ / collabs@ address on their website, and some have a creator application form. Never invent or guess email addresses. If the creator uses a contact database or a tool like CreatorsJet's sponsor directory, use what it returns.

## 4. Write the pitch

Read `references/templates.md` and adapt the right template. The rules that matter:
- **Subject line:** specific and about them ("Reel idea for [product] launch — 32K home cooks").
- **First line:** something real about the brand (a launch, a campaign you liked, how you use the product). Not "I hope this email finds you well".
- **The idea:** 1–2 concrete content concepts that fit the brand's goals (launch, awareness, sales, UGC for ads). This is what makes a pitch stand out.
- **Proof:** 1–2 numbers that matter for this brand (audience match, views per Reel, a past result) and the media kit link. Don't paste the whole kit.
- **Easy ask:** "Open to a quick chat?" or "Want me to send rates for this?" Keep the full rate card out of a first pitch unless the brand asked for it.
- **Length:** under 150 words for email, under 80 for a DM.

Write a **personalised version for each brand** the creator wants to pitch, not one email with the name swapped.

## 5. Follow-ups

Most deals come from follow-ups. Plan:
- Follow-up 1 after 4–5 business days: short, adds something new (a fresh result, a new idea, a timely hook).
- Follow-up 2 after another 7 days: last check-in, leave the door open.
- Then stop, and add the brand to a "retry in 3 months" list.

## 6. Inbound requests

When a brand reaches out first:
- Check it's real: the email domain matches the brand, the brand exists, and they don't ask for payment or "shipping fees". Fake brand deals that ask for money or credentials are a common scam.
- Ask for the brief, deliverables, timeline, usage rights, exclusivity and budget before quoting.
- For pricing, use the `creator-rates` skill if available. For the contract, use `contract-review`.

## 7. Output

Brand shortlist table (brand · why it fits · contact role · pitch angle), then the pitch emails or DMs ready to copy, then the follow-up schedule. Offer to track the outreach as a simple table (brand, contact, date sent, follow-up dates, status).

## With CreatorsJet (optional)

If the CreatorsJet connector is available: check the creator's media kit with `media_kit_get` and link it in the pitch; search for brands and contacts with the sponsor directory tools (`sponsor_search_brands`, then `sponsor_search_contacts`) if the creator's plan includes them; and confirm before any `sponsor_reveal_email`, since it uses credits. Without the connector, suggest a public media kit link as the single most useful attachment to a pitch.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `media-kit`: the link every pitch needs
- `creator-rates`: price the deal
- `contract-review`: check the agreement before signing
