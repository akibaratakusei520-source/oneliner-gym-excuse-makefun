"""Entry for make.fun's "The Funniest Gym Excuse".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it:

    I can't go to the gym today — my fitness tracker counted my walk to the fridge as a personal best and I've decided to retire at my peak.

One joke, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run.
"""
import os

LINE = "I can't go to the gym today — my fitness tracker counted my walk to the fridge as a personal best and I've decided to retire at my peak."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

# revised for make.fun submission — entrypoint kept verbatim, second edit for the record
