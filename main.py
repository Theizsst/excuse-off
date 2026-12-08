"""The One-Line Excuse-Off — entry program.

Writes one deadpan excuse for breaking production to
/output/entry.txt. Gate: UTF-8 text, 1 to 180 characters.
"""

import os

EXCUSE = (
    "In my defence, the migration ran perfectly: it migrated our "
    "customers to a competitor, which is still, technically, a "
    "successful migration."
)


def main() -> None:
    line = " ".join(EXCUSE.split())
    assert "\n" not in line, "the excuse must be a single line"
    assert 1 <= len(line) <= 180, f"excuse is {len(line)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
