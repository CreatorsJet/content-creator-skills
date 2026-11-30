#!/usr/bin/env python3
"""Check YouTube metadata against YouTube's published limits.

Usage: python check_metadata.py metadata.json
metadata.json: {"title": str, "description": str, "tags": [str, ...]}

Limits (YouTube Help, checked 2026-11): title <= 100 chars, description <= 5000
chars, tags <= 500 chars in total (a tag with a space counts its quotes too),
more than 60 hashtags => all ignored, chapters start at 0:00, >= 3 entries,
ascending, each >= 10 seconds.
"""
import json
import re
import sys

TS = re.compile(r"^\s*(?:(\d{1,2}):)?(\d{1,2}):(\d{2})\b\s*[-–—:]?\s*(.*)$")
HASHTAG = re.compile(r"(?<![\w#])#[^\s#]+")


def to_seconds(h, m, s):
    return int(h or 0) * 3600 + int(m) * 60 + int(s)


def check(meta):
    errors, warnings, info = [], [], []
    title = meta.get("title", "") or ""
    desc = meta.get("description", "") or ""
    tags = meta.get("tags", []) or []

    tlen = len(title)
    info.append(f"title: {tlen} chars")
    if not title.strip():
        errors.append("title is empty")
    if tlen > 100:
        errors.append(f"title is {tlen} chars; YouTube's maximum is 100")
    elif tlen > 70:
        warnings.append(f"title is {tlen} chars; it will be cut off in many places, so keep the hook in the first ~50")
    if "<" in title or ">" in title:
        errors.append("title contains < or >, which YouTube does not allow")

    dlen = len(desc)
    info.append(f"description: {dlen} chars")
    if dlen > 5000:
        errors.append(f"description is {dlen} chars; the maximum is 5000")
    if "<" in desc or ">" in desc:
        errors.append("description contains < or >, which YouTube does not allow")
    first_line = desc.strip().splitlines()[0] if desc.strip() else ""
    if first_line.startswith("http"):
        warnings.append("description starts with a link; the first line should describe the video")

    hashtags = HASHTAG.findall(desc) + HASHTAG.findall(title)
    info.append(f"hashtags: {len(hashtags)}")
    if len(hashtags) > 60:
        errors.append("more than 60 hashtags: YouTube will ignore all of them")
    elif len(hashtags) > 15:
        warnings.append(f"{len(hashtags)} hashtags; 1-3 relevant ones work better")

    chapters = []
    for line in desc.splitlines():
        m = TS.match(line)
        if m:
            chapters.append((to_seconds(*m.group(1, 2, 3)), line.strip()))
    if chapters:
        info.append(f"chapters: {len(chapters)}")
        if chapters[0][0] != 0:
            errors.append(f"first chapter must start at 0:00 (found: {chapters[0][1]!r})")
        if len(chapters) < 3:
            errors.append("chapters need at least 3 timestamps")
        for (a, la), (b, lb) in zip(chapters, chapters[1:]):
            if b <= a:
                errors.append(f"timestamps not ascending: {la!r} then {lb!r}")
            elif b - a < 10:
                errors.append(f"chapter {la!r} is {b - a}s long; each chapter must be at least 10s")
    else:
        warnings.append("no chapters found; add them for videos over ~3 minutes")

    tag_total = sum(len(t) + (2 if " " in t else 0) for t in tags) + max(len(tags) - 1, 0)
    info.append(f"tags: {len(tags)} ({tag_total} of 500 chars)")
    if tag_total > 500:
        errors.append(f"tags use {tag_total} chars; the maximum is 500")
    dupes = {t.lower() for t in tags if [x.lower() for x in tags].count(t.lower()) > 1}
    if dupes:
        warnings.append(f"duplicate tags: {', '.join(sorted(dupes))}")

    return errors, warnings, info


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as fh:
        meta = json.load(fh)
    errors, warnings, info = check(meta)
    for line in info:
        print(f"  {line}")
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print("PASS" if not errors else f"FAIL ({len(errors)} error(s))")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
