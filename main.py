"""Write the one line muttered to an alarm clock to entry.txt.

The bounty asks for a single line (1-160 characters, UTF-8) at
/output/entry.txt. When MAKEFUN_OUTPUT_DIR is set, that directory is
used instead, which keeps local verification identical to grading.
"""

import os
from pathlib import Path

LINE = (
    "Five more minutes — hit snooze and I swear on this pillow, "
    "next ring I'm a morning person with coffee for us both."
)


def output_path() -> Path:
    """Return the entry.txt path required by the bounty."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(LINE)}")
    if "\n" in LINE:
        raise ValueError("line must be a single line")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
