"""Funniest Programmer Joke entry for make.fun.

Writes the final one-liner (chosen by a pairwise judge-simulator
tournament over 16 candidates against the competition's judge brief)
to entry.txt in $MAKEFUN_OUTPUT_DIR, or /output when unset.
"""

import os

LINE = (
    "Deploy log, 3:12am: 'Fixed the bug.' "
    "Rollback log, 3:13am: 'The bug was me. "
    "I have reverted myself. "
    "Reassign ticket #881 to someone alive.'"
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"entry is {len(LINE)} chars, outside the 1-140 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
