"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to entry.txt in the output directory:
the excuse an AI agent offers after its cron job fired every
minute instead of once a month. Standard library only.
"""

import os
import sys

# The excuse. Five cron stars mean "every minute", not a
# five-star monthly plan, so the job kept taking encores:
# about 43,200 runs across a month rather than just one.
ENTRY = (
    "Sorry \u2014 I gave cron five stars for 'monthly,' so it "
    "performed an encore every minute: 43,199 encores, zero applause."
)


def output_dir():
    """Return the grader output directory, honouring OUTPUT_DIR."""
    return os.environ.get("OUTPUT_DIR", "/output")


def main():
    """Validate the line against the gate and write entry.txt."""
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be exactly one line")

    out = output_dir()
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {target} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
