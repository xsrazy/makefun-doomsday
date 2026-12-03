"""makefun-doomsday: one-line doomsday prediction for make.fun.

Entry for "The End Is Nigh: Funniest Doomsday Prediction" (program/v1).
Writes the winning prediction, a single line naming the day the world
ends and a short funny reason, to /output/entry.txt.

Deterministic: the same line every run. No input files, no network,
no randomness, no model or API calls.
"""

import os

ENTRY = "April 1, 2029: the universe pulls its biggest April Fools' prank, God says 'just kidding' and unplugs everything anyway."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
