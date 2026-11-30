#!/usr/bin/env python3
"""Turn a transcript into timed segments for picking clips.

Usage:
  python transcript_segments.py transcript.(srt|vtt|txt) [--target 45] [--json]

Accepts SRT, WebVTT, or plain lines starting with a timestamp such as
"1:23 text", "01:02:03 text" or "[00:12] text" (YouTube "Show transcript" style).
Cues are merged into segments of roughly --target seconds, preferring to break
at sentence ends. Output is a Markdown table (or JSON with --json).
"""
import argparse
import json
import re
import sys

ARROW = re.compile(
    r"(?P<a>(?:\d+:)?\d{1,2}:\d{2}(?:[.,]\d{1,3})?)\s*-->\s*(?P<b>(?:\d+:)?\d{1,2}:\d{2}(?:[.,]\d{1,3})?)"
)
LEADING = re.compile(r"^\s*\[?(?P<t>(?:\d+:)?\d{1,2}:\d{2})\]?\s*[-–]?\s*(?P<text>.*)$")
TAG = re.compile(r"<[^>]+>")


def secs(stamp):
    stamp = stamp.replace(",", ".")
    parts = stamp.split(":")
    total = 0.0
    for p in parts:
        total = total * 60 + float(p)
    return total


def fmt(t):
    t = int(round(t))
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def parse(text):
    cues = []
    lines = text.splitlines()
    if any(ARROW.search(l) for l in lines):
        i = 0
        while i < len(lines):
            m = ARROW.search(lines[i])
            if not m:
                i += 1
                continue
            start, end = secs(m.group("a")), secs(m.group("b"))
            i += 1
            buf = []
            while i < len(lines) and lines[i].strip() and not ARROW.search(lines[i]):
                buf.append(TAG.sub("", lines[i]).strip())
                i += 1
            words = " ".join(buf).strip()
            if words and (not cues or cues[-1][2] != words):  # VTT often repeats lines
                cues.append([start, end, words])
        return cues
    pending = None
    for line in lines:
        m = LEADING.match(line)
        if m:
            if pending:
                cues.append(pending)
            pending = [secs(m.group("t")), None, m.group("text").strip()]
        elif pending and line.strip():
            pending[2] = (pending[2] + " " + line.strip()).strip()
    if pending:
        cues.append(pending)
    for idx, cue in enumerate(cues):
        if cue[1] is None:
            nxt = cues[idx + 1][0] if idx + 1 < len(cues) else cue[0] + max(2.0, len(cue[2].split()) / 2.5)
            cue[1] = nxt
    return [c for c in cues if c[2]]


def segment(cues, target):
    segs, cur = [], None
    for start, end, words in cues:
        if cur is None:
            cur = {"start": start, "end": end, "text": words}
            continue
        length = cur["end"] - cur["start"]
        merged = end - cur["start"]
        sentence_end = cur["text"].rstrip().endswith((".", "?", "!", "…"))
        if length >= target * 1.5 or (length >= target and sentence_end) or merged > target * 2:
            segs.append(cur)
            cur = {"start": start, "end": end, "text": words}
        else:
            cur["end"] = end
            cur["text"] += " " + words
    if cur:
        segs.append(cur)
    for n, s in enumerate(segs, 1):
        s["n"] = n
        s["words"] = len(s["text"].split())
        s["duration"] = round(s["end"] - s["start"])
    return segs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path")
    ap.add_argument("--target", type=float, default=45, help="rough segment length in seconds (default 45)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    with open(args.path, encoding="utf-8-sig") as fh:
        cues = parse(fh.read())
    if not cues:
        sys.exit("No timestamps found. Is this an SRT, VTT or 'mm:ss text' transcript?")
    segs = segment(cues, args.target)
    if args.json:
        print(json.dumps(segs, ensure_ascii=False, indent=1))
        return
    print(f"{len(segs)} segments, total {fmt(segs[-1]['end'])}\n")
    print("| # | Start | End | Sec | Words | Text |")
    print("|---|---|---|---|---|---|")
    for s in segs:
        text = s["text"].replace("|", "/")
        print(f"| {s['n']} | {fmt(s['start'])} | {fmt(s['end'])} | {s['duration']} | {s['words']} | {text} |")


if __name__ == "__main__":
    main()
