#!/usr/bin/env python3
"""Write one fresh office joke to /output/entry.txt.

Draft 1: "The printer only jams when the deadline is due, which is why
I've started telling it the deadline is next week." (115 chars)
Revision 1: "The printer only jams on deadline day, so I started telling
it the deadline is next week." (89 chars) — cut "which is why" and
"when the deadline is due" as throat-clearing and wordiness.
Revision 2 (this pass): the lie itself is only half the joke, so add a
deadpan kicker that confirms the lie works — "It believes me." — and
switch to "Our printer" for a shared-office coworker voice. The twist
is still earned by the setup's own logic, the voice sounds overheard in
a break room, and no stock office line is used. Final line below.
"""

import os

JOKE = "Our printer only jams on deadline day, so I've started telling it the deadline is next week. It believes me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
