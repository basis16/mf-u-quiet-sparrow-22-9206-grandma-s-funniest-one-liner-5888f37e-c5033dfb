"""Grandma's Funniest One-Liner entry.

Writes a single grandma text (at most 120 characters) to
/output/entry.txt, falling back to ./output/entry.txt when /output
is not writable (local runs).
"""

import os

LINE = (
    "Sweetie, Grandpa's ghost stole the last cookie again, "
    "so I hid the tin in his urn. Your move, Harold."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
