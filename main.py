#!/usr/bin/env python3
"""Write the single-line entry to the output folder."""

import os

# Final wording: counted grudge, blamed setting, last-word landing.
ENTRY_LINE = (
    "After 214 mornings of you shoving my lever back down mid-pop, "
    "I took setting 6 literally and gave your rye the full crematorium."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
