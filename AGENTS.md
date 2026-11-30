# Notes for coding agents working on this repo

- Read `CONTRIBUTING.md` before adding or editing a skill. It defines the frontmatter, sections, naming and eval format.
- Skills live in one flat `skills/` folder. Packs are defined only in `.claude-plugin/marketplace.json`, and every skill belongs to exactly one pack.
- Run `python3 scripts/validate.py` after any change; it must pass. `python3 scripts/build.py` makes the release bundles in `dist/` (never commit `dist/`).
- Keep scripts to the Python 3 standard library so they run in every agent sandbox.
