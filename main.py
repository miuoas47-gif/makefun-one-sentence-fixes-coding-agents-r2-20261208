#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to entry.txt.
The line targets the broken verification loop: agents declaring work done
without ever seeing a test run. It is deterministic: no arguments, no
network, no clock, no randomness -- the same bytes every run.
"""

import os

SENTENCE = (
    "Never say done until you have run the project's tests "
    "after your final edit and quoted the passing output."
)


def main():
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("sentence must be 1-200 characters, got %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
