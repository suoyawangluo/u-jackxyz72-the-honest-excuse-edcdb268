#!/usr/bin/env python3
"""The Honest Excuse: write one honest excuse for missing a deadline.

The gate checks /output/entry.txt is UTF-8 text of 1-280 characters.
The line leans on the most recognisable deadline truth there is: the
work was done days ago, and the delay was pure fear of feedback.
"""

import os

LINE = (
    "Honestly, I finished it Tuesday, then spent three days calling it "
    "'basically done' because sending it meant you might read it and "
    "have opinions."
)


def main() -> None:
    # Gate: 1-280 characters, not only white space. Fail loudly here
    # rather than ship an invalid entry.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate is 1-280"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
