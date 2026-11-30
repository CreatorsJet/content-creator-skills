---
name: tiktok-shop-affiliate
description: "Helps creators earn as TikTok Shop affiliates: checks eligibility, picks products worth promoting (commission, ratings, sample availability, audience fit), plans video formats that sell (demo, problem/solution, comparison, unboxing, POV), writes hooks and script beats, and checks claims and disclosure compliance, plus LIVE selling basics. Use when a creator asks about TikTok Shop affiliate, how to sell on TikTok Shop, which products to promote, TikTok Shop videos, free samples, commission, product showcase, or a TikTok Shop LIVE. For general short video scripts, see short-video-script. For paid brand deals, see brand-pitch and creator-rates."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.2.0"
---

# TikTok Shop affiliate

Affiliate videos sell when they **show the product solving a real problem** in the first seconds, from someone the viewer trusts. The most common mistakes are picking products only for the commission, making ads that look like ads, and making claims the product can't back up. Fake or exaggerated claims also get videos removed and can cost the creator their Shop access.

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

## 1. Eligibility

Read `references/eligibility.md`. First say whether TikTok Shop runs in the creator's country at all (that's the real blocker in many countries, e.g. Canada); only then talk about follower thresholds. Tell the creator whether they can self-apply now, what's missing, and the other routes (for example being invited by a shop). Requirements differ by country and change often, so tell them to confirm in TikTok Studio or the Shop creator center.

## 2. Choose products

Ask for the niche, audience and price comfort, plus any products the creator already uses. Score candidate products on:
- **Fit:** would the creator's audience buy it, and would the creator use it without being paid? (essential)
- **Proof it sells:** ratings, reviews and sales volume shown in the Shop product marketplace.
- **Commission and price:** commission rate × a realistic price. Mid-priced impulse buys often beat high commissions on products nobody wants.
- **Demonstrability:** can the benefit be **shown** in 3 seconds (before/after, texture, a gadget working)?
- **Sample:** request a free sample when it's offered, because filming the real product converts far better than stock footage.
- **Seller reliability:** shipping times and return complaints. Bad delivery reviews come back to the creator's comments.

Recommend 3–5 products to start, with a reason each. Don't invent commission rates or ratings; ask the creator to read them from the marketplace.

## 3. Video formats that sell

Give 2–3 concepts per product, using these formats:
- **Demo / "watch this":** the product working, with no talking needed.
- **Problem → solution:** the frustration first, then the fix.
- **Comparison:** cheap vs expensive, before vs after, this vs the famous brand (honest).
- **Unboxing + first try:** a genuine reaction (only if it's genuinely good).
- **POV / routine:** the product used in a real day ("my 5-minute morning routine").
- **Objection buster:** answer the top question from comments or reviews.

Script beats for 15–45 seconds:
1. Hook (0–2 s): the result or the problem on screen, plus on-screen text. Use `video-hooks` for options.
2. Proof (2–15 s): show it working up close.
3. 1–2 benefits that matter to this audience, plus one honest caveat (it builds trust).
4. Price or offer, if there is one, and a CTA to the **orange cart / product link**.

For full scripts, use `short-video-script`.

## 4. Compliance check (before posting)

Check every script and caption:
- **Claims:** only claims the product listing or the creator's own experience supports. No medical, weight-loss, "cures", guaranteed income or before/after claims that can't be proven. Health, beauty and supplement products need the most care.
- **Disclosure:** the product link marks it as commercial, but if the creator got the product for free or is paid on top of commission, add a clear disclosure as their country requires (e.g. "#ad" / "gifted").
- **No misleading tactics:** no fake scarcity, no fake "I bought this myself" if it was gifted, no copying other creators' videos.
- **Restricted categories:** some products can't be promoted in some countries. Check the product's status in the Shop.

Flag anything that fails and rewrite it.

## 5. LIVE selling (optional)

LIVE often converts well once a creator has a few products that sell:
- Run 30–60 minute sessions on a fixed schedule.
- Pin 3–5 products and plan the order.
- Demo each product, answer questions live, repeat the offer every few minutes for new viewers, and run a time-limited deal only if the seller really offers one.
- Check LIVE eligibility in `references/eligibility.md`.

## 6. Output

```
## Eligibility
...

## Products to start with
| Product | Why it fits | Price × commission (from marketplace) | Demo idea | Sample? |
|---|---|---|---|---|

## Video concepts
### [Product]
1. [format] Hook: "..." · Beats: ... · CTA: ...

## Compliance check
✅ ... / ⚠️ fix: ...

## Posting rhythm
[a posting mix the creator can sustain, with enough normal content that the account doesn't become an ad feed]
```

## Common mistakes

- If the creator's country isn't a TikTok Shop market or eligibility is unclear, say that plainly first, then what they can check or do instead.
- Give every product concept a real hook line. For supplements, food or health products, add a safety and claims warning (only what the listing substantiates).

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `video-hooks`: the first two seconds
- `short-video-script`: full scripts for the concepts
- `tiktok-growth`: grow the audience the products sell to
- `creator-rates`: price paid deals when a brand wants more than commission
