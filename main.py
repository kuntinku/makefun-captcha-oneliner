#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line to /output/entry.txt, spoken in the CAPTCHA's own
voice: polite, suspicious, faintly smug. The joke turns on the
machine's tell for humanity — humans wobble — and its tiny bit of
power: fail the human, then order them to wobble on purpose.
"""

import os

ENTRY = (
    "Your mouse moved in a perfect straight line. Humans wobble. "
    "Start over \u2014 and this time, wobble."
)

# The competition gates entry.txt at 1-200 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
