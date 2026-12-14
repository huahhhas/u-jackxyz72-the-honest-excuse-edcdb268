import os

# Round 2 line: the previous entry (perfection in my head, twenty
# minutes old in reality) landed mid-field, so this one swaps the
# perfectionism angle for the more universal one — anxiety as a
# full-time job that crowds out the actual job. The hard part /
# easy part inversion is the twist; worrying for days instead of
# starting is the confession most people recognise from their week.
# Kept "six days" over "all week": a specific, slightly-too-honest
# number sounds truer than a round one, and the line stays one breath.
LINE = (
    "Honestly, I did the hard part — worrying about it for six days — "
    "and ran out of time for the easy part: doing it."
)


def main():
    # Write exactly one line, no trailing newline: the gate counts
    # characters (1-280), and a smaller text wins an exact tie.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
