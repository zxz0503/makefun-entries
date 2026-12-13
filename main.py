"""A one-star review, filed by the wallet itself.

The verdict lands in the output file and on screen. No refunds.
"""

import os

REVIEW = (
    "One star: he treats me like a vending machine with feelings, "
    "feeding me receipts and asking where the money went."
)


def file_the_review() -> None:
    """Store the review, aiming for the output folder first."""
    destination = os.path.join("/output", "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        with open(destination, "w", encoding="utf-8") as out:
            out.write(REVIEW)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as out:
            out.write(REVIEW)


if __name__ == "__main__":
    file_the_review()
    print(REVIEW)
