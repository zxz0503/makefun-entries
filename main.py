"""Entry for make.fun bounty: One Line: The Moon's Review of Earth.

Writes one line to /output/entry.txt (falls back to ./entry.txt locally).
"""

import os

LINE = 'Earth: great oceans, dramatic weather, residents keep leaving trash in my yard and calling it a historic achievement. 3 stars.'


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
