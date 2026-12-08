#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes one line, at most 200 characters, that a CAPTCHA challenge says
to the human trying to prove they are not a robot, to /output/entry.txt,
and prints the same line.

The line (67 characters, one line):

    Please select all squares containing a human. Let's start with you.

Why this line was chosen, out of six candidates judged head to head
(see CANDIDATES.md):

* The twist lands on the first read: the human becomes one of the grid
  squares to select. "Let's start with you" turns the polite
  instruction into an accusation in four words.
* It could only come from a CAPTCHA: squares, selection, and the human
  as the specimen. The voice is the machine's own — polite, suspicious,
  faintly smug.
* It is fresh: not the worn "you clicked too fast" paradox, not a
  riddle about hesitation, and it never explains its own punchline.
* Economy: 67 characters, two short sentences, every word earns its
  place, nothing to trim.

The program uses only the Python standard library. It writes the line
exactly as chosen, with no trailing newline, and leaves the output file
readable by every user (mode 0644, umask 022), as make.fun collects the
outputs as another user than the one the program runs as.
"""

import os
import stat
from pathlib import Path

# The final one-liner, chosen after a head-to-head contest of six
# candidates. One line, 67 characters, well under the 200 limit.
LINE = "Please select all squares containing a human. Let's start with you."

# The gate requires 1 to 200 characters of UTF-8 text, not only
# whitespace. Keep the check in the program so a future edit that
# breaks the limit fails loudly here instead of at the gate.
MAX_CHARS = 200


def output_path():
    """Return the output file path.

    make.fun runs the program with /output mounted; a local test run
    can point elsewhere with MAKEFUN_OUTPUT_DIR.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def validate_entry(text):
    """Check the line against the gate rules before writing it.

    Returns the text unchanged when it passes. Raises ValueError
    when the text is empty, only whitespace, longer than 200
    characters, or more than one line.
    """
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 200 limit" % len(text))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(path):
    """Write the line to path, readable by every user."""
    os.umask(0o022)
    text = validate_entry(LINE)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    os.chmod(path, 0o644)
    return path


def main():
    path = write_entry(output_path())
    print(LINE)
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
