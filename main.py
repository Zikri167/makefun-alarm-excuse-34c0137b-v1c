"""A guilty bedside alarm clock confesses in one line."""

import os

LINE = (
    "I tried to ring, but my second hand got stuck applauding your snoring, "
    "so I took the ovation and went back to sleep."
)


def main():
    """Write the excuse to the output file and print the same line."""
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
