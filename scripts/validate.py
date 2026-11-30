#!/usr/bin/env python3
"""Validate every skill and the marketplace against the Agent Skills spec and CONTRIBUTING.md.

Usage: python3 scripts/validate.py [--no-evals]
Exit code 1 if any error is found. Standard library only.
"""
import json

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESERVED_PLUGIN_PREFIXES = ("claude-", "anthropic-", "anthropics-", "cc-plugin-")
RESERVED_NAMES = {"claude", "anthropic", "claude-code", "agent-skills", "anthropic-agent-skills", "claude-plugins-official"}
PROFILE_LINE = "If `.agents/creator-profile.md` exists"
HOW_TO_ANSWER = "## How to answer\n\n- Answer what was asked first. Use the full output only when the request calls for it.\n- Never invent facts about the creator (experiences, results, numbers, places). Use clear `[placeholders]`, especially in sponsored content, where endorsements must be true.\n- Keep the workings behind the scenes: never mention files, scripts, skills, playbooks or sources you couldn't reach. Tell the creator what to do or check instead.\n- Never guess a count: run `scripts/count.py` when the skill has it, or count carefully. Totals must add up and rankings must follow scores.\n- Present rules of thumb as starting points to test, not facts.\n"
RELATED_LINE = 'Offer these to the creator as plain next steps, never by skill name.'

errors, warnings = [], []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def warn(where, msg):
    warnings.append(f"{where}: {msg}")


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    block, body = text[4:end], text[end + 5:]
    data, current = {}, None
    for line in block.splitlines():
        if not line.strip():
            continue
        if line[0] not in " \t":
            key, _, value = line.partition(":")
            key, value = key.strip(), value.strip()
            if value.startswith('"') and value.endswith('"') and len(value) >= 2:
                value = json.loads(value)
            elif value.startswith("'") and value.endswith("'") and len(value) >= 2:
                value = value[1:-1].replace("''", "'")
            data[key] = value if value else {}
            current = key
        elif current and isinstance(data.get(current), dict):
            k, _, v = line.strip().partition(":")
            data[current][k.strip()] = v.strip().strip('"')
    return data, body


def check_skill(skill_dir, all_names):
    name = skill_dir.name
    where = f"skills/{name}"
    md = skill_dir / "SKILL.md"
    if not md.exists():
        err(where, "missing SKILL.md")
        return
    text = md.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)
    if fm is None:
        err(where, "SKILL.md has no frontmatter")
        return
    extra = set(fm) - ALLOWED_KEYS
    if extra:
        err(where, f"frontmatter keys not accepted by Claude.ai: {sorted(extra)}")
    n = fm.get("name", "")
    if n != name:
        err(where, f"name {n!r} must match the folder name")
    if not NAME_RE.match(n or "") or len(n) > 64:
        err(where, "name must be lowercase letters/numbers/hyphens, max 64 chars")
    if "claude" in n or "anthropic" in n:
        err(where, "name must not contain 'claude' or 'anthropic'")
    d = fm.get("description", "")
    if not isinstance(d, str) or not d.strip():
        err(where, "description is empty")
        d = ""
    if len(d) > 1024:
        err(where, f"description is {len(d)} chars (max 1024)")
    if "<" in d or ">" in d:
        err(where, "description must not contain < or >")
    if d and not re.match(r"^[A-Z][a-z]+s\b", d):
        warn(where, "description should start with a third-person verb (Writes, Builds, Reviews…)")
    if "Use when" not in d:
        warn(where, "description should say 'Use when…'")
    for ref in re.findall(r"see ([a-z0-9-]+)", d):
        if ref not in all_names:
            err(where, f"description points to unknown skill {ref!r}")
    meta = fm.get("metadata", {})
    if not isinstance(meta, dict) or not meta.get("version"):
        err(where, "metadata.version missing")
    if fm.get("license") != "MIT":
        warn(where, "license should be MIT")

    lines = body.count("\n")
    if lines >= 500:
        err(where, f"SKILL.md body is {lines} lines (keep under 500)")
    if name != "creator-profile" and PROFILE_LINE not in body:
        err(where, "missing the standard '## Creator profile' section")
    if HOW_TO_ANSWER not in body:
        err(where, "missing the standard '## How to answer' block (see HOW_TO_ANSWER)")
    for section in ("## Output", "## Before you send"):
        if section not in body:
            err(where, f"missing '{section}' section")
    if "## Common mistakes" in body:
        err(where, "'## Common mistakes' is replaced by '## Before you send'")
    if not (skill_dir / "references" / "examples.md").exists():
        err(where, "missing references/examples.md (worked example)")
    if len(d) > 600:
        warn(where, f"description is {len(d)} chars; aim for 300-550")
    for block in re.findall(r"```.*?```", body, re.S):
        for other in all_names:
            if "-" in other and other in block:
                err(where, f"output template names skill {other!r}; templates are what the creator sees")
    local_count = skill_dir / "scripts" / "count.py"
    if local_count.exists() and local_count.read_text() != (ROOT / "scripts" / "count.py").read_text():
        err(where, "scripts/count.py differs from the root scripts/count.py")
    if "scripts/count.py" in body.replace(HOW_TO_ANSWER, "") and not local_count.exists():
        err(where, "mentions scripts/count.py but doesn't bundle it")
    if "## Related skills" not in body:
        err(where, "missing '## Related skills' section")
    elif RELATED_LINE not in body.split("## Related skills", 1)[1]:
        err(where, "Related skills must start with the standard line (RELATED_LINE)")
    else:
        related = body.split("## Related skills", 1)[1]
        for ref in re.findall(r"`([a-z0-9-]+)`", related):
            if ref not in all_names:
                err(where, f"Related skills names unknown skill {ref!r}")
    for ref in re.findall(r"`([a-z0-9-]+)` skill", body):
        if ref not in all_names:
            err(where, f"body mentions unknown skill {ref!r}")
    own = body.replace(HOW_TO_ANSWER, "")
    for path in set(re.findall(r"((?:references|scripts|assets)/[\w./-]+\.\w+)", own)):
        if not (skill_dir / path).exists():
            err(where, f"SKILL.md points to missing file {path}")

    refs = skill_dir / "references"
    if refs.exists():
        for f in refs.rglob("*"):
            if f.is_dir():
                err(where, f"nested folder in references/: {f.relative_to(skill_dir)}")
            elif f.suffix == ".md":
                t = f.read_text(encoding="utf-8")
                if t.count("\n") > 100 and not re.search(r"^#+ (Contents|Table of contents)", t, re.M | re.I):
                    warn(where, f"{f.name} is over 100 lines; add a table of contents")
    scripts = skill_dir / "scripts"
    if scripts.exists():
        for f in scripts.glob("*.py"):
            try:
                compile(f.read_text(encoding="utf-8"), str(f), "exec")
            except SyntaxError as e:
                err(where, f"{f.name} does not compile: {e}")
    for junk in skill_dir.rglob(".DS_Store"):
        err(where, f"remove {junk.relative_to(skill_dir)}")


def check_evals(skill_dir):
    where = f"skills/{skill_dir.name}/evals"
    evals = skill_dir / "evals"
    cases = [c for c in evals.iterdir() if c.is_dir() and c.name not in ("results", "files")] if evals.exists() else []
    if len(cases) < 3:
        err(where, f"{len(cases)} test case(s); at least 3 needed")
    for case in cases:
        cw = f"{where}/{case.name}"
        if not NAME_RE.match(case.name):
            err(cw, "case folder name must be lowercase-with-hyphens")
        prompt = case / "prompt.md"
        if not prompt.exists() or not prompt.read_text(encoding="utf-8").startswith("---\n"):
            err(cw, "prompt.md missing or without a settings block")
        cy = case / "case.yaml"
        if not cy.exists():
            err(cw, "case.yaml missing")
        else:
            t = cy.read_text(encoding="utf-8")
            if 'schema_version: "1.1"' not in t:
                err(cw, 'case.yaml needs schema_version: "1.1"')
            m = re.search(r"^name:\s*(\S+)", t, re.M)
            if not m or m.group(1) != case.name:
                err(cw, "case.yaml name must match the folder")
        graders = list((case / "graders").glob("*.md")) if (case / "graders").exists() else []
        if not graders:
            err(cw, "no graders")
        for g in graders:
            if not g.read_text(encoding="utf-8").startswith("---\ntype:"):
                err(cw, f"grader {g.name} needs the settings block (type/focus/weight)")


def check_marketplace(all_names):
    where = ".claude-plugin/marketplace.json"
    path = ROOT / where
    try:
        mp = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        err(where, f"cannot read: {e}")
        return
    for key in ("name", "owner", "plugins"):
        if key not in mp:
            err(where, f"missing {key}")
    if mp.get("name") in RESERVED_NAMES:
        err(where, "marketplace name is reserved")
    owners = {}
    for p in mp.get("plugins", []):
        pn = p.get("name", "?")
        if pn in RESERVED_NAMES or pn.startswith(RESERVED_PLUGIN_PREFIXES):
            err(where, f"plugin name {pn!r} is reserved")
        if not NAME_RE.match(pn):
            err(where, f"plugin name {pn!r} must be kebab-case")
        if not p.get("description"):
            err(where, f"plugin {pn} has no description")
        for s in p.get("skills", []):
            sname = Path(s).name
            if not (ROOT / s / "SKILL.md").exists():
                err(where, f"plugin {pn} lists missing skill {s}")
            owners.setdefault(sname, []).append(pn)
    for sname in all_names:
        if sname not in owners:
            err(where, f"skill {sname} is not in any plugin")
    for sname, ps in owners.items():
        if len(ps) > 1:
            err(where, f"skill {sname} is in several plugins: {ps}")


def main():
    check_eval_cases = "--no-evals" not in sys.argv
    skill_dirs = sorted(d for d in SKILLS.iterdir() if d.is_dir())
    names = {d.name for d in skill_dirs}
    for d in skill_dirs:
        check_skill(d, names)
        if check_eval_cases:
            check_evals(d)
    check_marketplace(names)
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{len(skill_dirs)} skills, {len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
