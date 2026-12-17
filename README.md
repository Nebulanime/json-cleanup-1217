# JSON Cleanup Sprint: One Program, Perfect Output

[![Bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![Rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Nebulanime/json-cleanup-1217/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![Reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Nebulanime/json-cleanup-1217/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

`main.py` materializes the judged Node.js 22 entry program at `/output/entry.txt`
without executing it. The entry reads a JSON array from stdin and prints the
cleaned array: the first record per `id` wins, later duplicates are dropped,
and ids are sorted numerically (so negative and large safe-integer ids order
correctly).

```js
import { readFileSync } from "node:fs";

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
```

## Usage

```sh
python3 main.py                     # writes /output/entry.txt
node /output/entry.txt < input.json # cleans a JSON array from stdin
```
