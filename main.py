"""The Honest Excuse: write one line to /output/entry.txt."""

import os

LINE = (
    "Sorry it's late \u2014 I kept it open in one of my forty tabs all "
    "week, which felt like progress until the deadline pointed out "
    "that tabs don't do work."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
