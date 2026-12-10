# SPDX-License-Identifier: MIT
"""Write the letter entry to /output/entry.txt."""

from pathlib import Path

ENTRY = Path("/output/entry.txt")

TEXT = (
    "Dear future me,\n"
    "\n"
    "Last Tuesday I woke at 3:11 a.m. to the chart flashing red. By the time the kettle boiled I had panic-sold into fees and a rebound that left me $312 light.\n"
    "\n"
    "Now after midnight I stand barefoot in the kitchen while the phone sleeps shut in the kitchen drawer."
)


def main() -> None:
    ENTRY.parent.mkdir(parents=True, exist_ok=True)
    ENTRY.write_text(TEXT, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
