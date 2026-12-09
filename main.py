#!/usr/bin/env python3
"""Wi-Fi Password Punchline entry runner.

Loads the one-line Wi-Fi joke from entry.txt next to this file and hands
the exact text to the make.fun harness via /output/entry.txt.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
TARGET = Path("/output/entry.txt")


def load_joke():
    """Read the joke, rejecting anything that is not exactly one line."""
    text = SOURCE.read_text(encoding="utf-8").strip()
    if not text or "\n" in text:
        raise SystemExit("entry.txt must hold exactly one non-empty line")
    if len(text) > 140:
        raise SystemExit("entry exceeds the 140-character cap")
    return text


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(load_joke(), encoding="utf-8")


if __name__ == "__main__":
    main()
