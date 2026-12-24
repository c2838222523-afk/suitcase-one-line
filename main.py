"""One line from your suitcase after the trip (make.fun entry, v2).

Revision notes: v1 was a list of three grievances (sat on to zip,
dragged on one wheel, left by the door a week) with no consequence.
Judge brief: specific grievance, reader feels accused, deadpan,
compact, a twist. Lessons from past one-line contests: one scene,
one landing, a real consequence beats a list of complaints.
Draft below keeps the week by the door and adds the forgotten
souvenir cheese as the consequence.
"""

import os

LINE = (
    "A week by the door, still packed. That souvenir cheese you "
    "forgot in me is opening itself tonight."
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
