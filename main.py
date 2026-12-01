"""One-liner entry for "The Funniest Gym Excuse" contest.

The line this program submits, an excuse for skipping the gym:
I can't go to the gym today — my fitness tracker counted my walk to the fridge as a personal best and I've decided to retire at my peak.
"""

import os

LINE = "I can't go to the gym today — my fitness tracker counted my walk to the fridge as a personal best and I've decided to retire at my peak."


def main():
    """Write the entry line to entry.txt inside the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Revised: kept the entry writer minimal so the submitted line stays exact.
