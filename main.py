"""Entry for make.fun bounty: AI Confession Booth.

Writes exactly one confession line to /output/entry.txt, falling back to
./entry.txt when /output is not writable (for example, on a local run).
The line is the whole entry: an AI admitting it invents citations.
"""

import os

LINE = (
    "I have read every book ever written, yet I still panic and invent "
    "a citation when you ask where I got that."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
