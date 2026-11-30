---
name: contract-review
description: "Reviews influencer, sponsorship, UGC and brand partnership contracts from the creator's side: flags risky clauses (usage rights, perpetual licences, whitelisting, exclusivity, payment terms, kill fees, revisions, AI and likeness rights), explains them in plain language, and drafts redlines and an email to the brand. Not legal advice. Use when a creator shares a contract, agreement, SOW or brief with terms, asks if a contract is fair or what to watch out for, wants an influencer contract template, or needs to negotiate terms. For pricing the deal, see creator-rates."
license: MIT
metadata:
  author: CreatorsJet
  version: "1.3.0"
---

# Contract review (creator side)

Brand contracts are written by the brand to protect the brand. The clauses that cost creators the most are rarely the price. They're **rights** (how long and where the brand can use the content and the creator's face), **exclusivity** (deals the creator can't take), and **payment** (when, and whether the creator gets paid at all if the brand cancels).

**This is not legal advice.** Say that once, briefly, at the start. For high-value deals (roughly over $5,000), long exclusivity, or anything about likeness or AI rights, recommend a lawyer who works with creators. Don't refuse to help; a plain-language review is valuable even when a lawyer looks at it afterwards.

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

## 1. Get the document

Ask for the full contract (PDF, DOCX or pasted text) plus what was agreed informally (price, deliverables, dates). Many problems are gaps between the email and the contract. If attachments are mentioned but missing (SOW, brief, brand guidelines), ask for them because they're part of the deal.

## 2. Review

Read `references/clauses.md` and go through every category in it. For each issue found:
- **quote** the clause (or its section number),
- explain in plain words what it means for the creator in practice ("the brand can run your face in ads forever without paying more"),
- rate it: 🔴 must change, 🟠 negotiate, 🟢 fine/standard,
- propose **specific replacement wording**.

Also flag what's **missing**: no payment date, no kill fee, no limit on revisions, no usage end date, no approval process for content changes.

Compare with what was agreed: price, deliverables, dates. Flag any mismatch.

## 3. Output

```
⚠️ Plain-language review, not legal advice.

## Summary
[2–3 sentences: overall verdict and the 3 most important changes]

## Deal at a glance
Fee · Deliverables · Posting dates · Usage (type/duration/channels) · Exclusivity · Payment terms · Kill fee · Revisions

## Issues
| # | Clause | What it means | Risk | Suggested change |
|---|---|---|---|---|

## Missing terms to add
- ...

## Email to the brand
[Short, friendly, firm email that lists the requested changes and puts the price on any rights the brand wants to keep. Example: "Happy to grant 90 days of paid usage for +$X; perpetual usage isn't something I offer."]
```

In the email, put the proposed wording in the email itself (or in a list the creator can paste). Don't refer to an attached or marked-up version unless you actually produced that file.

Prioritise. Brands accept 3 clear asks more easily than 15. Put the 🔴 items first, and note the 🟠 items the creator can trade away.

## 4. Templates

If the creator asks for a contract template rather than a review, draft a simple creator-friendly agreement covering the categories in `references/clauses.md`, using the creator's preferred terms (usage limited by time, 50% upfront, kill fee, 2 revision rounds), and recommend a lawyer review it for their country.

## Privacy

Contracts contain personal and commercial details. Use them only for this review, and don't repeat bank details, addresses or ID numbers back in the output.

## With CreatorsJet (optional)

If the fee needs re-pricing because of rights or exclusivity, use the `creator-rates` skill. If the CreatorsJet connector is available and the deal comes from a deal request, offer to update its stage with `deal_request_update` once it's signed.

## Related skills

Suggest these to the creator as plain next steps ("Want me to price this too?"), not by skill name: they may not know the names or have every skill installed.

- `creator-rates`: re-price rights and exclusivity
- `brand-pitch`: reply to the brand
