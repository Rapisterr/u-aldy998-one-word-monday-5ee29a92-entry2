"""One Word Monday — entry 2.

Writes the single word that best captures Monday morning:
the pull of the bed refusing to let go, a gravity all its own.
"""

import os

WORD = "Bedgravity"
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
