#!/usr/bin/env python3
"""Print one short excuse for forgetting a password again.

The joke treats a forgotten password as a promotion rather than a
failure: the secret becomes a mystery, and the reset email that
rescues the owner ends up sharing the credit for the story.
"""

import os


EXCUSE = (
    "I didn't forget my password — I promoted it to a mystery, "
    "and now the reset email gets co-author credit."
)

MAX_LENGTH = 140


def build_excuse():
    """Return the excuse with any stray surrounding space removed."""
    return EXCUSE.strip()


def check_excuse(text):
    """Keep the promise of the entry: one line, short, and non-empty."""
    if not text:
        raise ValueError("the excuse must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must fit on a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError("the excuse is longer than 140 characters")
    return text


def save_copy(text):
    """Write the same line for a harness that collects file output."""
    folder = "/output"
    if not os.path.isdir(folder):
        return
    target = os.path.join(folder, "entry.txt")
    try:
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def main():
    """Print the excuse once, then mirror it when a folder is ready."""
    line = check_excuse(build_excuse())
    print(line)
    save_copy(line)


if __name__ == "__main__":
    main()
