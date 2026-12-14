"""The Honest Excuse: one line for the boss, written to /output/entry.txt.

The confession is small and specific — a week of opening the file, feeling
a small dread, and drifting off to easier work — and the twist lands last:
the dreaded job itself took forty minutes.
"""

import os

LINE = (
    "Sorry it's late \u2014 I opened it every morning this week, felt a small "
    "dread, and went off to be useful somewhere easier; the actual work "
    "took forty minutes."
)

assert 1 <= len(LINE) <= 280


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
