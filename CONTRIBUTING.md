# Contributing and skill style guide

These rules keep every skill compatible with every agent that reads the [Agent Skills](https://agentskills.io/specification) format: Claude.ai, Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI and the agents `npx skills` supports. They also keep the collection consistent, so Claude can choose the right skill among dozens. `python3 scripts/validate.py` checks most of them.

## Layout

```
skills/<skill-name>/
  SKILL.md            # required
  references/*.md     # optional, loaded only when SKILL.md points to them
  scripts/*.py        # optional, Python 3 standard library only
  assets/             # optional, templates used in outputs
  evals/<case-name>/  # test cases (excluded from the zips the build makes)
```

- One flat `skills/` folder. Packs (plugins) are defined only in `.claude-plugin/marketplace.json`, and **each skill belongs to exactly one pack**.
- References sit one level below SKILL.md. Reference files don't point to further files.

## Frontmatter

Use only these keys. Claude.ai rejects any others.

```yaml
---
name: youtube-script
description: Writes ... Use when ... For X, see other-skill.
license: MIT
metadata:
  author: CreatorsJet
  version: "1.0.0"
---
```

- `name`: lowercase letters, numbers and hyphens, 64 characters or fewer, the same as the folder name, and never containing `claude` or `anthropic`. Naming pattern: `<platform>-<thing>` for platform-specific skills (`instagram-carousel`), and a plain noun phrase for cross-platform skills (`content-calendar`).
- `description`: **third person**, 1,024 characters or fewer, no `<` or `>`.
  1. What it does ("Writes…", "Builds…", "Reviews…").
  2. "Use when…" followed by the words creators actually type, including search phrases ("tiktok script", "instagram bio ideas") and casual wording.
  3. Boundaries with neighbouring skills: "For long-form YouTube scripts, see youtube-script."
- Bump `metadata.version` when a skill changes meaningfully.

## Body

- Under 500 lines. Assume the model is already smart: write down what it wouldn't know (platform rules, frameworks, numbers, traps), not general advice.
- Explain **why** rules matter instead of writing MUST or NEVER in capitals.
- Give one recommended default and an escape hatch, not a menu.
- Facts that change over time (character limits, hashtag caps, monetisation thresholds, benchmarks) go in a reference file with a `Last verified: YYYY-MM` line, so they're easy to refresh. SKILL.md links to it.
- Never invent numbers, quotes, timestamps, email addresses or stats about the creator. Mark placeholders clearly.
- Plain language for creators: no jargon a non-marketer wouldn't know without explaining it.

Every skill uses these sections in this order (headings can be adapted):

1. `# Title`, then 1–3 sentences on what a great result looks like and the most common mistake.
2. `## Creator profile`, using exactly this text:
   > If `.agents/creator-profile.md` exists (or the user shared a creator profile earlier in the conversation), read it first and only ask for what's missing or specific to this task. If there's no profile and this task needs several facts about the creator, suggest setting up a creator profile once. Do this quietly: never tell the creator a profile file wasn't found.
3. Workflow sections: inputs, numbered steps, output format with a template.
4. `## With CreatorsJet (optional)`: only where it helps the creator (media kit, rates, brand deals, analytics). One short paragraph. Name the tools of the CreatorsJet connector if they're used, and confirm before any write. It must never be needed for the skill to work.
5. `## Related skills`: a bullet list of skills to use next, by name.

## Evals

At least 3 test cases per skill in `evals/<case-name>/`, in the format `claude plugin eval` reads:

```
evals/<case-name>/
  prompt.md       # settings block, then the prompt exactly as a creator would type it
  case.yaml       # schema_version "1.1", name, expected_outcome
  graders/01-*.md # one checkable statement per file
```

`prompt.md`:
```markdown
---
tags: [creator-skills, <skill-name>]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

<realistic creator prompt with concrete details>
```

`case.yaml`:
```yaml
schema_version: "1.1"
name: <case-name>
expected_outcome: |
  <what a good result contains>
```

`graders/01-<few-words>.md`:
```markdown
---
type: llm
focus: trace
weight: 1
---

<one statement that can be checked against the output>
```

Cases should be realistic and varied: one typical request, one with little information (does the skill ask for or assume the right things?), and one edge case or trap (invented stats, a scam brand, an over-limit title, a missing disclosure…). Write 2–4 graders per case, each one checkable.

## Releasing

1. `python3 scripts/validate.py` must pass.
2. Update `CHANGELOG.md` and the `version` fields in `.claude-plugin/marketplace.json`.
3. `python3 scripts/build.py` makes `dist/` (Claude.ai upload zips and per-pack plugin folders for directory submissions).

## Lessons from test runs

- Lead with the direct answer in the first 2–3 lines; offer the long version as a next step.
- Never name other skills to the creator ("use creator-rates"). Offer the next step in plain words; the creator may not have that skill installed.
- When a creator asks "what should I charge" or "how much", give at least a starting number with its caveat, never only a pointer elsewhere.
- Recommendations must be consistent with the numbers shown in the same answer.
