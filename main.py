"""Entry for make.fun bounty: Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one expired-session line to /output/entry.txt, falling
back to ./entry.txt on a local run. Twelve minutes of diary entries.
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
