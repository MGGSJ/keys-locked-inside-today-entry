#!/usr/bin/env python3
"""Write a one-sentence excuse, in the keys' own voice, to entry.txt."""
import os

SENTENCE = (
    "I locked myself in on purpose: after 4,127 trips in a pocket full of "
    "cough drops, I deserved one jangle-free evening in my bowl with the "
    "thermostat set to 22 degrees."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
