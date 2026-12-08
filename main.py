#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

make.fun bounty: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083
Writes a single sentence (max 280 characters) to /output/entry.txt.

Pure standard library, deterministic, no network, no input files.
"""

import os

SENTENCE = (
    "You look like someone who waves at dogs from car windows, "
    "and honestly, the dogs are right to wave back."
)


MAX_CHARS = 280


def main() -> None:
    if not 1 <= len(SENTENCE) <= MAX_CHARS:
        raise ValueError(
            f"sentence is {len(SENTENCE)} characters, "
            f"outside the 1-{MAX_CHARS} character gate"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
