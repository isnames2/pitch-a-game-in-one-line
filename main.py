#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes a single original game pitch line (137 characters, inside the
competition's 1-140 character gate) to /output/entry.txt. Pure standard
library, no network, deterministic: the same bytes are written on every
run. The pitch is validated against the character gate before writing.
"""

import os
import stat

# Output file mode 0644: readable by everyone, writable by the owner.
OUTPUT_MODE = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH

PITCH = (
    "Inkbound Cartographer: the map you draw in ink is the world you must "
    "survive \u2014 rivers you sketch flood, mountains you cross out collapse."
)

# Competition rule: the pitch must be a single line of 1-140 characters.
MAX_CHARS = 140
MIN_CHARS = 1

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_pitch(pitch: str) -> None:
    """Enforce the 1-140 character gate before anything is written."""
    if len(pitch) < MIN_CHARS:
        raise ValueError("pitch must not be empty")
    if len(pitch) > MAX_CHARS:
        raise ValueError(
            f"pitch is {len(pitch)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in pitch:
        raise ValueError("pitch must be a single line")


def main() -> None:
    validate_pitch(PITCH)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")
    os.chmod(OUTPUT_PATH, OUTPUT_MODE)


if __name__ == "__main__":
    main()
