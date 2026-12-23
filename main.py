"""One line from your suitcase after the trip.

v1 -> v2 revision: v1 stated the grievance plainly ("left by the front
door unopened for a whole week") but had no texture -- any bag could say
it. v2 replaces the generic summary with three specific, instantly
recognizable suitcase moments in escalating order: being sat on to force
the zip shut (overpacking), being dragged home on one good wheel (the
broken wheel everyone limps home with), and then the abandonment by the
door. The punchline lands last: a week later it is still full of dirty
laundry, so the neglect is not just the suitcase's problem anymore.
"""

import os

LINE = (
    "You sat on me to zip me shut, dragged me home on one good wheel, "
    "then left me by the door for a week — still full of dirty laundry."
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
