"""Entry for make.fun bounty: Your Session Has Expired: The One-Line Version That Hurts.

Writes one line to /output/entry.txt (falls back to ./entry.txt locally).
"""

import os

LINE = 'Your session expired 12 minutes ago; everything you typed since then was a diary entry.'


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
