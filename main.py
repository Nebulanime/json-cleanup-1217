"""Materialize the judged entry program at /output/entry.txt.

The bounty ("JSON Cleanup Sprint: One Program, Perfect Output") is judged on
the text of the entry program itself, so this script embeds it verbatim and
writes it out unchanged: stdlib only, no network, no extra whitespace, and the
entry program is never executed here.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000

# Coordinator-calibrated entry text, byte-for-byte (ends with one newline).
ENTRY = '''import { readFileSync } from "node:fs";

// Read the whole JSON array from stdin (input is always valid).
const records = JSON.parse(readFileSync(0, "utf8"));

// One pass: index by id, keeping only the first record for each id,
// so later duplicates (even with different fields) are dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Numeric comparison (not string order), so negative and large
// safe-integer ids sort correctly. All other fields stay untouched.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);

process.stdout.write(JSON.stringify(cleaned));
'''


def checked(entry: str) -> str:
    """Return the entry text unchanged, or raise if it breaks the rules."""
    if not entry:
        raise ValueError("entry text must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            "entry text is {} chars, over the {}-char limit".format(
                len(entry), MAX_CHARS
            )
        )
    return entry


def write_entry(path: str = OUTPUT_PATH, entry: str = ENTRY) -> str:
    """Write the entry text to `path` exactly, byte-for-byte."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    text = checked(entry)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    write_entry()
