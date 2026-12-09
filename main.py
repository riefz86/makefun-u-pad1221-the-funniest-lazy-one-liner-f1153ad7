"""The Funniest Lazy One-Liner — make.fun entry program.

Writes a single lazy one-liner to /output/entry.txt.
The line is 116 characters, one line, about being lazy.
"""

import os

LINE = (
    "My smartwatch just awarded me 10,000 steps — "
    "I was only shaking the TV remote loose from between the couch cushions."
)

# Bounty RULES for the one-liner: exactly one line of text, non-empty,
# no embedded newlines or control characters, and short enough to be a
# one-liner (200 characters max). Enforced at runtime so a bad edit to
# LINE fails loudly instead of silently writing an invalid entry.
MAX_LINE_CHARS = 200


def validate_line(line):
    """Raise ValueError with a clear message if the line breaks the RULES."""
    if not line or not line.strip():
        raise ValueError("one-liner must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("one-liner must be exactly one line (no newlines)")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("one-liner must not contain control characters")
    if len(line) > MAX_LINE_CHARS:
        raise ValueError(
            f"one-liner is {len(line)} characters, over the "
            f"{MAX_LINE_CHARS}-character limit"
        )
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main():
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
