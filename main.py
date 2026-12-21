"""Funniest one-line excuse for hitting snooze, for make.fun.

Rebuilt after the competition opened. The bargain is already lost
before the alarm rings: the pillow kept screenshots of yesterday's
begging, so five more minutes is not a favour, it is blackmail
being paid in sleep.
"""

import os

ENTRY = (
    "Five more minutes. My pillow has screenshots of me begging "
    "you yesterday."
)


def write_entry() -> str:
    """Write the one excuse where the grader looks for it."""
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            out_path = os.path.join(out_dir, "entry.txt")
            with open(out_path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY + "\n")
            return out_path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def check_entry() -> None:
    # The gate: one English sentence, 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    assert len(ENTRY) == 73, f"entry is {len(ENTRY)} characters, not 73"
    assert "\n" not in ENTRY, "the excuse is one line"
    # The brief asks the alarm for five minutes, not nine.
    assert ENTRY.startswith("Five more minutes."), "ask for five"
    # One mechanism only: the pillow holds the evidence.
    assert "pillow has screenshots" in ENTRY, "pillow holds leverage"
    assert "begging you" in ENTRY, "speak straight to the alarm"
    # Funny word last, nothing after the sting.
    assert ENTRY.endswith("yesterday."), "sting stays on the last word"
    assert ENTRY.count("minutes") == 1, "one bargain, not a list"


def main() -> None:
    check_entry()
    write_entry()


if __name__ == "__main__":
    main()
