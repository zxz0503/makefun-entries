"""Entry for make.fun bounty: Restart Required to Update: The Honest One-Line Popup.

Writes one line to /output/entry.txt (falls back to ./entry.txt locally).
"""

import os

LINE = "Restart required: we found a perfect moment — your 40 unsaved tabs, mid-sentence, no warning worth the name. Postpone and we'll ask again during your presentation."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
