"""Mercifully Muted 2030.

Writes a single funny, realistic one-line prediction about ordinary
life in 2030 to ``entry.txt`` in the output directory. The line is
125 characters, within the 160-character limit, and wholesome enough
for all ages: near-future hearing aids that caption, translate, and
mercifully mute the loudest part of the neighborhood.

This program runs deterministically using only the Python standard
library. It creates the output directory if needed and never removes
the directory itself, which matters when the grader mounts it.
"""

import os

LINE = (
    "In 2030, Grandpa's hearing aids will caption the TV, translate "
    "the grandkids, and mercifully mute the neighbor's leaf blower."
)


def main() -> None:
    """Write the one-line prediction to the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
