"""Three-word production outage alert.

Prints one line of at most 140 characters: a three-word alert followed
by a brief parenthetical reason, and writes it to /output/entry.txt.
The joke: our redundancy was real, our geography was not.
"""

import os

ALERT = "Failover Failed Over"
REASON = "both nodes shared one closet"
LINE = f"{ALERT} ({REASON})"


def check_form(line):
    """Fail loudly if the line ever breaks the contest form."""
    assert "\n" not in line, "alert must be a single line"
    assert 1 <= len(line) <= 140, "alert must fit in 140 characters"
    assert len(ALERT.split()) == 3, "alert must be exactly three words"
    assert line.endswith(")") and REASON, "reason must be parenthetical"


def main():
    check_form(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
