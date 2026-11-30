---
name: creator-rates
description: "Prices creator work from real rate-card data: builds a rate card or a quote with creation, paid usage, whitelisting, exclusivity, raw footage and bundles priced separately, assesses brand offers, and drafts the counter-offer, with a bundled quote calculator. Use when a creator asks how much to charge, influencer rates, ugc rates, a rate card, a sponsorship price, whether an offer is fair, or how to negotiate a brand deal or price usage rights. For the contract terms themselves, see contract-review."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.3.0"
---

# Creator rates and quotes

Creators usually undercharge because they price the post and give away the **rights** for free. A deal has three separate parts: **creation** (making the content), **distribution** (posting it to the creator's audience) and **rights** (what the brand can do with it afterwards: paid ads, how long, exclusivity). Price each one, and the quote becomes easy to defend and to negotiate.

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

- Deliverables: platform and format, number of pieces, length.
- Creator's numbers on the platform of the deliverable: followers, **average views** for the format (last 10 posts), and niche.
- Usage: organic only, or paid ads / whitelisting / Spark Ads? For how many months?
- Exclusivity: which competitors, and for how long?
- Extras: raw footage, revisions, link in bio, story frames, deadlines.
- The brand's offer, if there is one.
- Currency.

## 2. Base price per deliverable

Read `references/benchmarks.md`. Start from the benchmark median for the creator's tier and format, then adjust with judgement:
- **Up** for: views well above the tier's typical level, a high-value niche (beauty, fashion, finance, tech), strong past results, high production (scripting, location, editing), tight deadlines.
- **Down** for: low average views compared with followers, a first deal in the niche, and a fit so good that the creator wants the relationship.
- Cross-check with **views**: a reasonable range is roughly $10–$30 per 1,000 average views for short-form, and more for YouTube integrations in high-value niches. If the follower-based price and the view-based price disagree a lot, trust views and say why: the **recommended number must sit inside the range you show**. If you go above the view-based range (strong niche, proven results, high production), say exactly which factor justifies it.

Always show a **range and a recommended number**, never a single "market price". The benchmark data is self-reported list prices, so present it that way.

## 3. Rights and extras (priced on top of creation)

Starting points to adjust; say they're rules of thumb:
- **Paid usage / whitelisting / Spark Ads:** +30% of the creation fee per month of usage (so 3 months = +90%). Offer 30/60/90-day options, and price perpetual usage high or refuse it.
- **Exclusivity:** +10–30% per month of exclusivity depending on how broad the category is. Narrow means named competitors or one product type ("no other protein bars", "no other sunscreen") and is cheap. Broad means a whole category ("no skincare", "no beauty", "no food or drink brands") and is expensive. Unpaid exclusivity is a red flag.
- **Raw footage:** +50% of the creation fee.
- **Extra revisions** beyond 1–2 rounds, rush delivery under 7 days, link in bio, extra story frames: line items.
- **Bundles:** 10–15% off when bundling several deliverables or a multi-month partnership, in exchange for commitment. Discounts should buy something.

## 4. Build the quote

Use the bundled calculator so the maths and line items are consistent:

```bash
python scripts/quote.py --item "Instagram Reel" 600 --item "Story x3" 250 \
  --usage-months 3 --exclusivity-months 2 --exclusivity-rate 0.15 \
  --raw --bundle-discount 0.10 --currency USD
```

Run `python scripts/quote.py -h` for all options. It prints a line-item table and a total.

## 5. Output

1. **Recommended quote** as a line-item table (creation, usage, exclusivity, extras, discount, total).
2. **A walk-away number for each option you quote** (e.g. organic only: lowest $X; with 3 months usage: lowest $Y), so it's clear which package it applies to and it never contradicts a price you just offered. Add which items they can trade away instead of dropping the price (fewer usage months, a narrower exclusivity, no raw footage). If you don't use the tier benchmark (e.g. views are well below the tier), say why in one line.
3. **A message to the brand**, ready to send: confident, short, with options (e.g. "Organic only: $X · With 3 months of paid usage: $Y"). Options give the brand a choice other than no.
4. If there's an offer on the table, assess it plainly: fair, low, or a rights grab. Then give a **counter-offer**.

## Negotiation tips to share

- Ask for the budget first ("Do you have a budget range for this?").
- Never lower the price without removing scope.
- Payment terms matter: ask for 50% upfront for new brands, and net 30 or faster.
- Gifted-only offers are fine if the creator wants the product, but they don't come with usage rights or a posting obligation.

## With CreatorsJet (optional)

If the CreatorsJet connector is available, offer to save the rates to the creator's media kit rate card (`media_kit_get`, then `media_kit_upsert_item`). Confirm the prices first, and never publish prices the creator hasn't approved. CreatorsJet also has free calculators for Instagram, TikTok and YouTube pricing and UGC rates at creatorsjet.com.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `contract-review`: check the rights the price covers
- `media-kit`: publish the rate card
- `brand-pitch`: reply to the brand
