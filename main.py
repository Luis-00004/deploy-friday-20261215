"""Write Luis's one-line entry about deploying on a Friday.

Angle: a Friday deploy is handing the neighbor your baby with a
feeding chart and a note that sets the escalation threshold absurdly
high -- call only if she's on fire, crying is normal. The twist is
weekend on-call triage: you know it will scream all weekend, so you
pre-forgive the noise and leave.
"""

import os
import sys

ENTRY = (
    "Deploying on Friday is handing the neighbor your baby, a feeding "
    "chart, and a note: 'Call only if she's on fire. Crying is normal.'"
)


def main() -> None:
    target = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    try:
        if len(sys.argv) <= 1:
            os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
