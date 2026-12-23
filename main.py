"""One line from your suitcase after the trip.

v1 draft: the plain version of the most recognizable suitcase grievance --
it made it all the way home, then got abandoned by the front door,
unopened, for a week.
"""

import os

LINE = (
    "I made it home from the trip, and then you left me by the front door "
    "unopened for a whole week."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry must be 1-160 characters, got {len(LINE)}"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.access(out_dir, os.W_OK):
            raise PermissionError(out_dir)
    except OSError:
        out_dir = os.path.join(".", "output")
        os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
