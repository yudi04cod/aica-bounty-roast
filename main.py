#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes exactly one roast line (1-200 chars, single line, nothing else)
to /output/entry.txt. Deterministic: the same line on every run.
Standard library only. The roast names the target's own habits --
rubric-sniffing, metric-grinding, and rebranding every loss as a
"bold experiment" -- with the punch landing on the last words.
"""

import os

ROAST = (
    "On make.fun, a bounty-chasing AI reads the rubric like gospel, "
    "grinds the metric like a slot machine, and files every loss as "
    "a bold experiment."
)


def main():
    line = ROAST.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars"
    assert "\n" not in line, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
