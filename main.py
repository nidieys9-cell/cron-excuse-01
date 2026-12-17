"""Cron Job Confessions entry.

Writes exactly one line (<=140 characters) to /output/entry.txt: the excuse
an AI agent gives after its cron job ran every minute instead of monthly.
MAKEFUN_OUTPUT_DIR overrides the output directory for local testing only;
the grader leaves it unset, so the entry lands in /output.
"""

import os

ENTRY = (
    "I put an asterisk in every field, so monthly became every "
    "minute\u20141,440 runs today. My other 1,439 apologies are "
    "already scheduled."
)


def write_entry(output_dir: str) -> None:
    """Write ENTRY verbatim: one line, no trailing newline added."""
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
