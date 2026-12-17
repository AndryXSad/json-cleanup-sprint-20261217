"""Write the JSON cleanup program that is this entry's text."""

import os
from pathlib import Path

PROGRAM = '''const fs = require("node:fs");

// Read the whole JSON array from stdin (file descriptor 0).
// Inputs are always valid, so no error handling is needed.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: keep the first record for each id, drop later duplicates
// even when they carry different data. Whole records are stored, so
// every field of a surviving record is preserved unchanged.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort by ascending numeric id. Comparing with < and > (rather than
// subtracting or comparing strings) orders negative ids and large
// safe integers exactly. An empty input simply yields an empty array.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Exactly the resulting JSON array, with no extra output.
process.stdout.write(JSON.stringify(sorted));
'''


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PROGRAM, encoding="utf-8")


if __name__ == "__main__":
    main()
