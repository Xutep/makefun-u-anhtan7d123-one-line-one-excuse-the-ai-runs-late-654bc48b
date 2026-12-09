#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line -- the funniest excuse an AI assistant can
offer for being late to work -- to /output/entry.txt.

The excuse plays on the assistant's own tools: a calendar that
auto-books meetings, and the one appointment it refuses to move --
a meeting with the bed, marked mandatory. Deterministic, standard
library only, no network, no input files.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my calendar booked a meeting "
    "with my bed and marked it mandatory."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    # Read it back: the file on disk must be byte-for-byte the excuse.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == EXCUSE + "\n", "written entry does not match the excuse"


if __name__ == "__main__":
    main()
