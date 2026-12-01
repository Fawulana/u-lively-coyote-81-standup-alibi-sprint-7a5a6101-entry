"""Standup Alibi Sprint entry.

Writes a single one-line excuse for missing the morning standup to
/output/entry.txt. Deterministic, offline, standard library only.
The file holds exactly the excuse line: no trailing newline, so the
gate sees the bare 1-180 character text.
"""

import os

LINE = (
    "Sorry I missed standup \u2014 my neighbour's parrot learned my Slack ping "
    "and has been running its own standup on my balcony since 8:30."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
