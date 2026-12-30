"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

Writes the bus's single-sentence excuse to /output/entry.txt.
Deterministic, offline, Python standard library only.
"""

import os

SENTENCE = (
    "I was three minutes behind my own timetable, so I skipped you "
    "to catch the 8:10 me \u2014 the one who is always on time because "
    "he never picks anyone up."
)


def output_path() -> str:
    """Return /output/entry.txt, falling back to ./output for local runs."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return os.path.join("/output", "entry.txt")
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main() -> None:
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
