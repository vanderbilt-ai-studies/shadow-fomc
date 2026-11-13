# Snapshots

One folder per meeting run input, defined in [`../meetings.json`](../meetings.json). Rules are in
[SPEC §4](../../SPEC.md#4-inputs-and-cutoffs); the tool is [`scripts/snapshot.py`](../../scripts/snapshot.py).

```
<snapshot>/
  manifest.json   # snapshot name, meeting, cutoffs, items
  items/...       # one file per item
  FROZEN.json     # written by `freeze`; never edit a frozen snapshot
```

## Cutoffs (exclusive, Eastern Time)

| Item types | Cutoff |
| --- | --- |
| `speech`, `testimony`, `interview`, `essay`, `press_conference`, `dissent_statement` | **Fed communication:** midnight at the start of the second Saturday before the meeting |
| `statement`, `implementation_note`, `sep`, `minutes`, `vote_record`, `roster`, `economic_data` | **Data:** midnight at the start of the meeting's first day (i.e. through 11:59:59 p.m. the night before); for `-early`, the same instant as the Fed-communication cutoff |

An item must be published **strictly before** its cutoff. A new type must be added to
`ITEM_TYPES` in `scripts/snapshot.py` with its cutoff category before it can be used.

## Manifest items

| Field | Required | Notes |
| --- | --- | --- |
| `id` | yes | Unique within the snapshot |
| `type` | yes | One of the types above |
| `title` | yes | |
| `source_url` | yes | http(s) URL of the original public source |
| `published_at` | yes | ISO date/time **with offset** (`2026-12-04T08:30:00-05:00`), or a bare date (`2026-11-20`), which is treated as 11:59:59 p.m. ET that day |
| `retrieved_at` | yes | ISO date/time with offset |
| `path` | yes | File path relative to the snapshot folder, normally under `items/` |
| `member` | no | Member slug, for member-specific items |

Collection scripts should add items with `snapshot.add_item(...)`, which refuses late items,
duplicates, and changes to frozen snapshots. The validator also rejects files that aren't in
the manifest.
