#!/usr/bin/env python3
"""Build distributable bundles into dist/.

  dist/claude-ai/<skill>.zip      one zip per skill, for Claude.ai "Upload a skill"
  dist/plugins/<pack>/            standalone plugin folder per pack (with plugin.json,
                                  README.md, LICENSE) for Anthropic directory submission
  dist/plugins/pack-<pack>.zip    the same folder zipped ("Upload plugin")

Evals, caches and OS junk are left out. Standard library only.
Usage: python3 scripts/build.py
"""
import json
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SKIP_DIRS = {"evals", "__pycache__"}
SKIP_FILES = {".DS_Store"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
MAX_FILES = 512
MAX_TEXT_BYTES = 256 * 1024


def skill_files(skill_dir):
    for f in sorted(skill_dir.rglob("*")):
        rel = f.relative_to(skill_dir)
        if f.is_file() and not (set(rel.parts) & SKIP_DIRS) and f.name not in SKIP_FILES:
            yield f, rel


def zip_dir(src, dest_zip, arc_root):
    with zipfile.ZipFile(dest_zip, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            if f.is_file():
                z.write(f, Path(arc_root) / f.relative_to(src))


def main():
    mp = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "claude-ai").mkdir(parents=True)
    (DIST / "plugins").mkdir(parents=True)

    for skill_dir in sorted((ROOT / "skills").iterdir()):
        if not (skill_dir / "SKILL.md").exists():
            continue
        out = DIST / "claude-ai" / f"{skill_dir.name}.zip"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for f, rel in skill_files(skill_dir):
                z.write(f, Path(skill_dir.name) / rel)

    problems = []
    for p in mp["plugins"]:
        pdir = DIST / "plugins" / p["name"]
        (pdir / ".claude-plugin").mkdir(parents=True)
        manifest = {
            "name": p["name"],
            "displayName": p.get("displayName", p["name"]),
            "description": p["description"],
            "version": p.get("version", mp.get("metadata", {}).get("version", "1.0.0")),
            "author": p.get("author", {"name": mp["owner"]["name"]}),
            "homepage": p.get("homepage"),
            "repository": p.get("homepage"),
            "license": p.get("license", "MIT"),
            "keywords": p.get("tags", []),
        }
        manifest = {k: v for k, v in manifest.items() if v}
        (pdir / ".claude-plugin/plugin.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        names = []
        for s in p["skills"]:
            src = ROOT / s
            names.append(src.name)
            for f, rel in skill_files(src):
                dest = pdir / "skills" / src.name / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, dest)
        shutil.copy2(ROOT / "LICENSE", pdir / "LICENSE")
        readme = [
            f"# {manifest['displayName']}",
            "",
            manifest["description"],
            "",
            "Part of Creator Skills by CreatorsJet, a free, open collection of agent skills for content creators. "
            "Each skill is a folder with a SKILL.md file that tells Claude how to do one creator task well, "
            "plus reference notes and small scripts where they help. Skills work on their own; the optional "
            "CreatorsJet connector adds live media kits, rates and sponsor search.",
            "",
            "## Skills",
            "",
            *[f"- `{n}`" for n in names],
            "",
            f"Source, other packs and install options: {manifest.get('repository', manifest.get('homepage', ''))}",
            "",
        ]
        (pdir / "README.md").write_text("\n".join(readme), encoding="utf-8")
        files = [f for f in pdir.rglob("*") if f.is_file()]
        if len(files) > MAX_FILES:
            problems.append(f"{p['name']}: {len(files)} files (directory limit {MAX_FILES})")
        for f in files:
            if f.suffix.lower() not in IMAGE_EXT and f.stat().st_size > MAX_TEXT_BYTES:
                problems.append(f"{p['name']}: {f.relative_to(pdir)} is over 256 KiB")
        zip_dir(pdir, DIST / "plugins" / f"pack-{p['name']}.zip", ".")

    n_skills = len(list((DIST / "claude-ai").glob("*.zip")))
    print(f"Built {n_skills} skill zips in dist/claude-ai and {len(mp['plugins'])} plugins in dist/plugins")
    for prob in problems:
        print(f"ERROR {prob}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
