"""Where the GPS Finally Gives Up - make.fun entry (program/v1).

Writes a single 89-character line to /output/entry.txt: the thing a GPS
says out loud at the moment it finally stops trying to place you.
Deterministic: no time, no randomness, no network, no environment input.
The output file holds exactly the line, with no trailing newline,
so its character count is the line length (89, inside the 1-200 gate).
"""

import os

LINE = (
    "You have reached your destination: nowhere. "
    "Please step out and think about your choices."
)


assert 1 <= len(LINE) <= 140, "line must fit the 1-140 character gate"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
