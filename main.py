"""Washing machine excuse entry.

Writes one first-person line to /output/entry.txt when that
directory is available, otherwise to a local entry.txt fallback,
and prints the line for local verification.
"""

import os

LINE = (
    "I ate your left grey ankle sock on the spin cycle because "
    "you left wet towels rotting in me since Tuesday — call it rent for the mildew."
)


def output_path():
    """Return the grader path if writable, else a local fallback."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
