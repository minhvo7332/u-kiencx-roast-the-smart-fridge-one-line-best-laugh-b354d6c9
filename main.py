#!/usr/bin/env python3
"""Roast the Smart Fridge — make.fun entry (program/v1).

Writes one roast line (<=160 chars) to /output/entry.txt. Deterministic:
the line is a constant, no network, no model calls, no environment reads,
nothing outside the repo.
"""

import os

LINE = "The ice dispenser sounds like a demolition crew at 3 a.m., then drops exactly one cube, as if it charges by the piece."

# 118 chars, one line, one sentence. The joke is two-beat: the setup is a
# real, specific fridge behaviour (the ice maker is absurdly loud at night),
# and the sting lands at the end — after all that demolition noise it drops
# exactly one cube, as if the fridge were charging by the piece. Fresh angle:
# no milk-ordering stock joke, no generic smart-home talk; the behaviour
# belongs to this gadget alone. The payoff clause ("as if it charges by the
# piece") is the last thing read, so the turn closes the line.


def main() -> None:
    text = LINE
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip() == text and text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Outputs are collected as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
