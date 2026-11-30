# Creator Skills

**Agent skills for content creators**: YouTube, Instagram, TikTok, captions, content planning, repurposing and brand deals.

24 skills that teach Claude (and any agent that supports [Agent Skills](https://agentskills.io)) how to do real creator work well: scripts people watch to the end, titles that earn the click, captions that get found, calendars you can keep up with, media kits brands answer, fair rates, and contracts without nasty surprises.

Free and MIT-licensed. Built by [CreatorsJet](https://www.creatorsjet.com) using data from nearly 12,000 creator media kits.

## Install

**Claude Code**

Install the base pack, then the packs you need (each line adds the marketplace if it isn't there yet):

```bash
/plugin install creator-toolkit --marketplace creatorsjet/creator-skills
/plugin install youtube-creator --marketplace creatorsjet/creator-skills
/plugin install instagram-creator --marketplace creatorsjet/creator-skills
/plugin install tiktok-creator --marketplace creatorsjet/creator-skills
/plugin install brand-deals --marketplace creatorsjet/creator-skills
```

On older Claude Code versions: `/plugin marketplace add creatorsjet/creator-skills`, then `/plugin install <pack>@creator-skills`.

**Claude.ai and the Claude desktop app**

Customize → Plugins → Add marketplace → `creatorsjet/creator-skills`, then install the packs you want. Or upload single skills from the [releases](https://github.com/creatorsjet/creator-skills/releases) (Customize → Skills → Upload a skill).

**Codex, Cursor, GitHub Copilot, Gemini CLI and 70+ other agents**

```bash
npx skills add creatorsjet/creator-skills
```

Add `--skill youtube-script` to install a single skill.

**Manually:** copy any folder from `skills/` into your agent's skills folder (`~/.claude/skills/`, `.agents/skills/`, …).

## Start here: your creator profile

Run **`creator-profile`** once. It saves your niche, audience, numbers, voice and goals to `.agents/creator-profile.md` (or gives you a block to paste into your Claude Project). Every other skill reads it first, so outputs sound like you and you don't answer the same questions twice.

## Packs and skills

### Creator Toolkit: `creator-toolkit` (works on every platform)
| Skill | What it does |
|---|---|
| [creator-profile](skills/creator-profile) | Saves your niche, audience, numbers, voice and goals for every other skill |
| [video-hooks](skills/video-hooks) | Scores and writes hooks for the first seconds (spoken, on-screen text, first frame) |
| [short-video-script](skills/short-video-script) | Scripts for TikTok, Reels and Shorts, timed second by second, with a shot list |
| [caption-and-hashtags](skills/caption-and-hashtags) | Captions for each platform, 3–5 hashtags, #ad disclosure, alt text |
| [content-calendar](skills/content-calendar) | Content pillars and a calendar you can batch-film, exportable to Notion or Sheets |
| [video-repurposing](skills/video-repurposing) | Long video → ranked clips with real timestamps, plus a carousel, thread and newsletter |
| [analytics-review](skills/analytics-review) | Reads your analytics exports and tells you what to do more of |

### YouTube Creator Skills: `youtube-creator`
| Skill | What it does |
|---|---|
| [youtube-channel-launch](skills/youtube-channel-launch) | Niche, channel name, setup, first 10 videos, path to monetization |
| [youtube-video-ideas](skills/youtube-video-ideas) | A ranked bank of video ideas with real demand behind them |
| [youtube-script](skills/youtube-script) | Long-form scripts that hold viewers, with B-roll notes and chapters |
| [youtube-title-thumbnail](skills/youtube-title-thumbnail) | Title + thumbnail packages, critiques and an A/B test plan |
| [youtube-seo](skills/youtube-seo) | Description, chapters, tags, plus a pre-publish metadata check |

### Instagram Creator Skills: `instagram-creator`
| Skill | What it does |
|---|---|
| [instagram-bio](skills/instagram-bio) | Bio, searchable name field, link strategy and a highlights plan |
| [instagram-carousel](skills/instagram-carousel) | Slide-by-slide carousels people save and share |
| [instagram-stories](skills/instagram-stories) | Story sequences that drive replies, clicks and sales |
| [instagram-growth](skills/instagram-growth) | How ranking works, your best posting times, engagement rate, a 30-day plan |

### TikTok Creator Skills: `tiktok-creator`
| Skill | What it does |
|---|---|
| [tiktok-growth](skills/tiktok-growth) | Profile, For You feed, TikTok SEO, posting rhythm, monetization programs |
| [tiktok-trends](skills/tiktok-trends) | Find trends and adapt them to your niche |
| [tiktok-shop-affiliate](skills/tiktok-shop-affiliate) | Pick products and make TikTok Shop videos that sell |

### Brand Deal Skills: `brand-deals`
| Skill | What it does |
|---|---|
| [media-kit](skills/media-kit) | Media kit content that brands actually reply to |
| [brand-pitch](skills/brand-pitch) | Brand shortlist, personalised pitches, follow-ups, scam checks |
| [creator-rates](skills/creator-rates) | Rates and quotes from 263 real rate cards, with usage and exclusivity priced separately |
| [contract-review](skills/contract-review) | Clause-by-clause review incl. AI/likeness rights, redlines, an email to the brand |
| [ugc-creator](skills/ugc-creator) | Start and grow as a UGC creator: portfolio, niche, finding brands |

## Try it

- "Write a 10-minute YouTube script about budget travel in Japan for beginners."
- "Give me 5 hooks for a Reel about my 5am routine, and tell me which one is strongest."
- "Here's my SRT from last week's podcast. Find the best clips for TikTok."
- "A skincare brand offered $300 for a Reel plus 12 months of ad usage. Is that fair?"
- "Review this influencer contract before I sign it." *(attach the PDF)*

## Optional: the CreatorsJet connector

Every skill works on its own. If you also connect [CreatorsJet](https://www.creatorsjet.com/mcp), some skills can do more: `creator-profile` fills itself from your account, `media-kit` publishes a live kit, `creator-rates` saves your rate card, and `brand-pitch` searches the sponsor directory. Skills always ask before changing anything.

## Quality

- Every skill follows the [Agent Skills spec](https://agentskills.io/specification) and Anthropic's authoring guidelines, and uses only the frontmatter keys Claude.ai accepts.
- Facts that change (character limits, monetization thresholds, benchmarks) live in dated reference files and are re-checked before each release.
- Each skill has at least 3 test cases in `evals/`, runnable with `claude plugin eval`.
- Skills never make up stats, timestamps, trends or email addresses, and flag anything that needs checking.

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), then run:

```bash
python3 scripts/validate.py
```

## License

[MIT](LICENSE) © CreatorsJet
