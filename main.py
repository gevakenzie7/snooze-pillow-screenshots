"""The funniest one-line excuse for hitting snooze, for make.fun.

The negotiation is not with the blanket or a dream: the pillow
already holds the evidence. It has screenshots of yesterday's
begging, so five more minutes is not a request, it is a payment.
"""

import os

ENTRY = (
    "Five more minutes. My pillow has screenshots of me begging "
    "you yesterday."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    assert len(ENTRY) == 73, f"entry is {len(ENTRY)} characters, not 73"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY.startswith("Five more minutes."), "ask for five, not nine"
    assert "pillow has screenshots" in ENTRY, "the pillow holds the evidence"
    assert "begging you" in ENTRY, "the excuse speaks straight to the alarm"
    assert ENTRY.endswith("yesterday."), "the sting stays on the last word"
    assert ENTRY.count("minutes") == 1, "one negotiation, not a list of excuses"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        # Local run outside the grading container.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
