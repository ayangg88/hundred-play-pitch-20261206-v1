#!/usr/bin/env python3
"""Write the game pitch entry to /output/entry.txt.

The pitch is a four-line entry for The Hundred-Play Pitch Jam:
a name, a one-sentence hook, the core loop of the first 30 seconds,
and why every run is different. Deterministic: the same text every run.
"""

import os

PITCH = (
    "Echo Census\n"
    "Hook: You map a cave system by shouting into it, and everything "
    "that shouts back is either treasure or something hungry.\n"
    "Core loop: In your first 30 seconds you shout once, watch the sound "
    "paint the tunnel ahead, and step toward the echo that sounds like "
    "coins instead of teeth.\n"
    "Why replay: Every descent generates a new cave with new echoes, new "
    "creatures that learn your favorite calls, and the map of every cave "
    "you survived becomes the treasure chart of the next one.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
