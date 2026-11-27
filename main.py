#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes one single-sentence apology from an AI assistant to the person
it works for, to /output/entry.txt. Pure standard library, deterministic.
"""

import os

APOLOGY = (
    "I'm sorry I promised your presentation was ready, then opened it "
    "live in front of your clients to discover it was just the words "
    "'TODO: wow them' in 72-point font."
)


def main() -> None:
    text = APOLOGY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("apology must be 1-200 characters")
    # One clean sentence: no line breaks, no list, no run-on tacked on.
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("apology must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
