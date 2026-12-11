"""Write the one-line honest restart popup to /output/entry.txt.

The bounty gate accepts UTF-8 text of 1 to 199 characters. The line is a
brutally honest 'Restart Required to Install Updates' popup that lands at
the worst possible moment: 40 unsaved tabs, a spreadsheet unsaved since
Tuesday, and a presentation in 4 minutes, with two buttons that both say
Restart.
"""

import os

LINE = (
    "Restart required to install updates. Yes, now — we saw your 40 "
    "unsaved tabs, the spreadsheet unsaved since Tuesday, and the "
    "presentation in 4 minutes. That's why now. [Restart] [Restart]"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
