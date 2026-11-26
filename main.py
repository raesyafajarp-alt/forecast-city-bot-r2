#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't -- round 2.

One deadpan weather bulletin for Drizzleford, a city that does not
exist. The bulletin starts flat and official, then the weather itself
escalates: rain, then rain, then rain with a rain chaser -- and the
sun has taken annual leave. The joke comes from the weather, not from
a pun bolted on, and the city name fits the forecast.

Writes the single fixed line (<=120 chars) to /output/entry.txt.
Deterministic: every run produces the exact same bytes.
"""

import os

ENTRY = (
    "Tomorrow in Drizzleford: rain, then rain, then rain with a rain "
    "chaser. The sun has taken annual leave."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 120


def validate_entry(text: str) -> str:
    """Check the entry against the gate rules and return it unchanged."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if text.strip() != text:
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def _write_entry(text: str, path: str) -> None:
    """Write the entry with no trailing newline; the gate counts every char."""
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    entry = validate_entry(ENTRY)
    _write_entry(entry, OUTPUT_PATH)


if __name__ == "__main__":
    main()
