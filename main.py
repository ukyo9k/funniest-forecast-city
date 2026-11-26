#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't.

Writes one line, the funniest weather forecast for the invented city
of Drizzlewick, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
/output/entry.txt).

Python 3 standard library only; no network access.
"""

import os

FORECAST = (
    "In Drizzlewick, expect light rain falling sideways, then upwards, "
    "with the clouds giving up entirely by 4 pm."
)


MAX_CHARS = 120  # competition gate: entry line must stay under this


def main() -> None:
    if len(FORECAST) > MAX_CHARS:
        raise ValueError(
            f"Forecast is {len(FORECAST)} chars, over the {MAX_CHARS}-char gate"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORECAST + "\n")


if __name__ == "__main__":
    main()
