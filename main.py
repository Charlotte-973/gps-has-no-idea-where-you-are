#!/usr/bin/env python3
"""make.fun entry: The GPS Has No Idea Where You Are.

Writes a single joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt.
"""

import os

JOKE = "In 200 feet, turn left. I have no idea what's there, but I've never sounded this sure."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
