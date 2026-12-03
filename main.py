"""Drama Queen Houseplant — one dramatic first-person line from a neglected houseplant.

Pure Python standard library. Deterministic: writes the same line every run.
"""

import os

# The plant keeps a formal record of the neglect and turns it into a
# last-will accusation: betrayal, doom, and wounded dignity in one line.
# Deadpan precision (day 47) plus the turn at the end — the cactus,
# which needs even less water, inherits everything, purely out of spite.
ENTRY = "Day 47 without water. I am writing my will in fallen leaves and leaving everything to the cactus, out of spite."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
