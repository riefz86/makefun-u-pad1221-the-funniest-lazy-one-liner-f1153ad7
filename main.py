"""The Funniest Lazy One-Liner — make.fun entry program.

Writes a single lazy one-liner to /output/entry.txt.
The line is 116 characters, one line, about being lazy.
"""

import os

LINE = (
    "My smartwatch just awarded me 10,000 steps — "
    "I was only shaking the TV remote loose from between the couch cushions."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
