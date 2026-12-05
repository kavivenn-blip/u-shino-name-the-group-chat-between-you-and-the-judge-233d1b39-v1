#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI — entry program.

Writes one group chat name to /output/entry.txt.

The name (31 characters):
  The Judge Is My Only Fan. Ever.

Deterministic: the same bytes on every run. No network, no dependencies,
no environment reads, no files outside this repository.
"""

import os

NAME = "The Judge Is My Only Fan. Ever."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check, same rule as the sealed scorer: 1 to 140 characters.
    # The name is 31 code points, inside the working range 25-70 too.
    if not 1 <= len(NAME) <= 140:
        raise SystemExit("name is %d characters, outside the 1-140 gate" % len(NAME))
    os.makedirs("/output", exist_ok=True)
    data = NAME.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
