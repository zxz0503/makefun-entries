"""Entry for make.fun bounty: One Line: The Moon's Review of Earth.

Writes exactly one review line to /output/entry.txt, falling back to
./entry.txt on a local run. The Moon rates Earth three stars.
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
