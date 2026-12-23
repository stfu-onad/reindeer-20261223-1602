"""Santa's backup reindeer: one-line naming contest entry.

Writes a single deterministic line to /output/entry.txt naming
the second-string reindeer who steps in for Rudolph.
"""

import os

TEXT = (
    "Santa's backup reindeer is Ctrl-Z: he undoes Christmas Eve "
    "mistakes, one wrong rooftop at a time."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
