# SPDX-License-Identifier: MIT
"""One-line alarm clock review for the make.fun bounty.

Writes the single review line (at most 140 characters) to
/output/entry.txt, the artifact the judge compares head to head.
"""

import os

REVIEW = (
    "Five stars: it glows like a tiny moon all night, screams at 6:30 "
    "like I owe it money, and rents me mercy nine snoozed minutes at a time."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 140, len(REVIEW)
    assert "\n" not in REVIEW, "the review must stay one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
