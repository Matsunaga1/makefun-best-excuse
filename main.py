"""Entry for make.fun's "Best Excuse Wins" bounty.

Writes one line - the funniest excuse for missing a deadline - to
/output/entry.txt.
"""

import os

LINE = "I didn't miss the deadline - it knocked at midnight, saw my inbox, and quietly rescheduled itself out of respect."


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
