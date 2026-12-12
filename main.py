"""One-line excuse entry for the make.fun "It Works on My Machine" bounty.

The joke: the code is fine, production is the flaky partner. Running this
module writes that single line to /output/entry.txt, falling back to a
local entry.txt when /output is not writable, and echoes it to stdout.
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
