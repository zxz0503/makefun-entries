"""Entry for make.fun bounty: It Works on My Machine: One Line Excuse.

Writes one line to /output/entry.txt (falls back to ./entry.txt locally).
"""

import os

LINE = 'It works on my machine — production is simply a machine with commitment issues.'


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
