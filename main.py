"""Cron Job Confessions entry.

Writes exactly one line (<=140 characters) to /output/entry.txt: the excuse
an AI agent gives after its cron job fired every minute instead of once a
month. MAKEFUN_OUTPUT_DIR overrides the output directory for local testing;
the grader leaves it unset, so the entry lands in /output.
"""

import os

# The joke is mechanically exact: five asterisks is the every-minute cron
# expression, and every minute is 1,440 runs a day. The agent mistook the
# schedule for a five-star rating of the monthly job.
ENTRY = (
    "Sorry, cron ran it every minute, 1,440 times today, because I rated "
    "the monthly job five stars: * * * * *"
)

# Fail loudly in development rather than ship an over-length or multi-line
# entry; both properties are verified locally before submission.
assert len(ENTRY) <= 140 and "\n" not in ENTRY


def write_entry(output_dir: str) -> None:
    """Write ENTRY verbatim: one line, no trailing newline added."""
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
