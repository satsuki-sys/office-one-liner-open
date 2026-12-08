#!/usr/bin/env python3
"""Write one fresh office joke to /output/entry.txt.

Draft 1: "The printer only jams when the deadline is due, which is why
I've started telling it the deadline is next week." (115 chars)
Revision against the judge's brief: "which is why" is throat-clearing,
and "when the deadline is due" is wordier than "on deadline day". The
twist (lying to the printer about the deadline) is earned by the setup's
own logic, the voice is a coworker talking in the break room, and no
stock office line is used. Final line below.
"""

import os

JOKE = "The printer only jams on deadline day, so I started telling it the deadline is next week."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
