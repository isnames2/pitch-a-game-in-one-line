#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes a single original game pitch line (137 characters) to
/output/entry.txt. Pure standard library, no network, deterministic:
the same bytes are written on every run.
"""

import os
import stat

PITCH = (
    "Inkbound Cartographer: the map you draw in ink is the world you must "
    "survive \u2014 rivers you sketch flood, mountains you cross out collapse."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
