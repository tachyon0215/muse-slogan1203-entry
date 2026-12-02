#!/usr/bin/env python3
"""Emit the slogan chosen for the make.fun one-line slogan contest.

The winning line is assembled from its three beats plus the platform
name, sanity-checked, and then dropped into the output directory as
``entry.txt``. Nothing here depends on the clock, the network, or any
random source, so repeated runs always produce the same bytes.
"""

import os

# The slogan, kept as pieces so the rhythm of the line stays visible:
# three short imperatives in a row, then the name of the site itself.
BEATS = ("Build it", "enter it", "win it")
SITE = "make.fun."
LIMIT = 140  # contest ceiling for a single-line entry, in characters


def render_line() -> str:
    """Join the beats and the site name into the finished slogan."""
    return ", ".join(BEATS) + ": " + SITE


def check_line(line: str) -> None:
    """Refuse to ship anything that is not one tidy line of text.

    The checks mirror the contest rules in plain form: some text must
    exist, it must fit under the character ceiling, and it must be a
    single line with no padding or stray control characters.
    """
    complaints = []
    if not line:
        complaints.append("nothing to submit")
    if len(line) > LIMIT:
        complaints.append(f"{len(line)} characters is over the {LIMIT} limit")
    if line != line.strip():
        complaints.append("leading or trailing spaces present")
    if any(ch in line for ch in "\n\r\t"):
        complaints.append("line breaks or tabs present")
    if complaints:
        raise SystemExit("bad slogan: " + "; ".join(complaints))


def destination() -> str:
    """Where the grader expects the entry file to land."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def run() -> None:
    line = render_line()
    check_line(line)
    with open(destination(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    run()
