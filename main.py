#!/usr/bin/env python3
"""A dog's one-line Yelp review of the doorbell.

Writes the review to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when that variable is set, for local testing). Standard library only,
no network calls.
"""

import os

REVIEW = (
    "★★★★★ The doorbell rang. I barked. The intruder left. "
    "47 saves today, zero treats. I am the security system. "
    "This is my job."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
