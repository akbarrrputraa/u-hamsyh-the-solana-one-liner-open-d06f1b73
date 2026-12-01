"""The Solana One-Liner Open — make.fun bounty entry.

Writes a single line of copy pitching Solana to someone who has never
used the network, capped at 200 characters, to /output/entry.txt.

The line pitches the network itself (what it does, who it is for, what
it enables): near-instant settlement for less than a penny, with no
bank, no waiting and no borders. No coin, no price, no promised return.
Standard library only; fully deterministic.
"""

import os

# The one-liner. 115 characters, one line, plain reading for someone
# outside crypto. Concrete (about a second, less than a penny) and
# specific to what the Solana network does, not to any coin or price.
LINE = (
    "Solana sends money anywhere on Earth in about a second, "
    "for less than a penny \u2014 no bank, no waiting, no borders."
)


def output_path():
    """Path of the file the grader reads, from the harness environment."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    """Validate the line against the gate, then write it exactly once."""
    text = LINE.strip()
    if not text:
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > 200:
        raise SystemExit("entry line exceeds 200 characters")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
