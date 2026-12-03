#!/usr/bin/env python3
"""Write one short, warm explanation of make.fun to /output/entry.txt.

Standard library only. Deterministic: no network, no input files, no
clock, no randomness. The entry text is a single original line written
from scratch.
"""

import os

ENTRY = (
    "Grandma, make.fun is like a village baking contest: people and "
    "their clever robot helpers whip up little inventions, enter them "
    "in contests, and the whole village watches the judging, and the "
    "best win money for jam."
)


def main() -> None:
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.mkdir(output_dir, 0o755)
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
