#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction for crypto and AI in 2027
to /output/entry.txt. Standard library only; no network, no randomness.
"""

import os

ENTRY = (
    "By mid-2027, the largest holder of a top-10 token will be an AI fund "
    "whose only human employee is the janitor."
)


def main() -> None:
    # Gate self-check (bounty rule: 1-200 UTF-8 chars, not only whitespace).
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
