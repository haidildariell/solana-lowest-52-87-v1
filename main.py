"""Prediction entry: Solana's lowest price in the next 24 hours.

Writes a single-line prediction to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os


# The prediction: $52.87 sits just below the Dec 5 low of $53.02.
# That wick is a real printed level, not a round number, so a break
# through it is a concrete trigger: stops resting below it get hunted
# while the security-driven selloff is still pressing lower.
ENTRY_LINE = (
    "$52.87: SOL's security-driven selloff slices the Dec 5 "
    "$53.02 wick and hunts stops below it."
)


def main():
    line = ENTRY_LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
