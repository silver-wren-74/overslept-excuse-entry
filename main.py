"""Oversleeping excuse one-liner for make.fun.

Writes the single judged line to /output/entry.txt.
Revision pass vs judge order (works as an excuse, fresh turn,
lands in one reading, concrete detail, tight wording): cut the
filler so the boss's doorway standup lands as the final beat,
keeping the exact 6:47 alarm and the 11 snoozes as the specifics.
"""

import os

LINE = (
    "Alarm rang 6:47; I snoozed it 11 times, so my boss moved "
    "the 9 a.m. standup to my bedroom doorway."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
