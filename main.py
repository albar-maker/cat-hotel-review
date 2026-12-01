"""Cat Hotel Review: One Line, No Mercy.

Entry for make.fun bounty #16. Prints the one-line cat hotel review
to stdout and nothing else.
"""

import os

ENTRY = (
    "One star: the food arrived late, the bed had a human in it, "
    "and the staff woke me up to admire how cute I am."
)


def load_entry():
    """Return the entry text.

    Prefer the sibling entry.txt when it exists, so the printed
    line always matches the submitted entry file. Fall back to
    the ENTRY constant when the file is missing or empty.
    """
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    try:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read().strip()
    except (OSError, UnicodeDecodeError):
        text = ""
    if text:
        return text
    return ENTRY


def main():
    print(load_entry())


if __name__ == "__main__":
    main()
