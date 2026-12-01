#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence -- the apology a housecat gives after knocking
a full cup of coffee onto a keyboard, with no genuine regret anywhere --
to /output/entry.txt. Standard library only, no network.
"""

import os

SENTENCE = (
    "I'm sorry your coffee drowned the keyboard, but you parked a warm, "
    "steaming cup on the exact sunny square I nap on every afternoon, "
    "so I took it as room service."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
