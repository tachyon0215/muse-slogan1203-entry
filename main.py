#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One-Line Slogan for make.fun".
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = 'Build it, enter it, win it: make.fun.'
TEXT = LINE + "\n"
MAX_CHARS = 140


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def slogan_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    return {
        "characters": len(body),
        "names_the_platform": body.endswith("make.fun."),
        "has_triplet_arc": all(w in body for w in ("Build it", "enter it", "win it")),
        "stays_short": len(body) <= 40,
    }

def main() -> None:
    validate(TEXT)
    profile = slogan_profile(TEXT)
    if not all(profile[key] for key in ("names_the_platform", "has_triplet_arc", "stays_short")):
        raise ValueError("slogan lost its platform name, its triplet arc, or its brevity")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
