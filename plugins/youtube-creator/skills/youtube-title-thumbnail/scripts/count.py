#!/usr/bin/env python3
"""Count characters, words and spoken runtime so answers never guess a count.

Usage:
  python3 count.py "text to count"          # one text
  python3 count.py --file draft.txt          # a file (each blank-line block counted)
  echo "text" | python3 count.py -           # stdin
  python3 count.py --limit 150 "bio text"    # also check a limit

Characters are counted the way Instagram, TikTok and YouTube do in practice:
every Unicode code point, including emoji parts and line breaks. Runtime uses
150 spoken words per minute (2.5 per second). Standard library only.
"""
import argparse
import re
import sys

WPM = 150


def stats(text):
    words = re.findall(r"[^\s]+", text)
    spoken = [w for w in words if not re.fullmatch(r"[#@][^\s]+|https?://\S+|[^\w\s]+", w)]
    secs = round(len(spoken) / WPM * 60)
    return {
        "chars": len(text),
        "chars_no_newlines": len(text.replace("\n", "")),
        "words": len(words),
        "spoken_words": len(spoken),
        "runtime": f"{secs // 60}:{secs % 60:02d}",
        "hashtags": len(re.findall(r"(?<![\w#])#[^\s#]+", text)),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("text", nargs="?", help="text to count, or - for stdin")
    ap.add_argument("--file", help="count each blank-line-separated block of this file")
    ap.add_argument("--limit", type=int, help="flag texts over this many characters")
    a = ap.parse_args()
    if a.file:
        with open(a.file, encoding="utf-8") as fh:
            blocks = [b.strip("\n") for b in re.split(r"\n\s*\n", fh.read()) if b.strip()]
    elif a.text == "-" or (a.text is None and not sys.stdin.isatty()):
        blocks = [sys.stdin.read().rstrip("\n")]
    elif a.text is not None:
        blocks = [a.text]
    else:
        ap.print_help()
        sys.exit(2)
    over = 0
    for i, b in enumerate(blocks, 1):
        s = stats(b)
        flag = ""
        if a.limit is not None and s["chars"] > a.limit:
            flag, over = f"  OVER LIMIT by {s['chars'] - a.limit}", over + 1
        label = f"[{i}] " if len(blocks) > 1 else ""
        print(f"{label}{s['chars']} chars · {s['words']} words · {s['spoken_words']} spoken · ~{s['runtime']} spoken · {s['hashtags']} hashtags{flag}")
    sys.exit(1 if over else 0)


if __name__ == "__main__":
    main()
