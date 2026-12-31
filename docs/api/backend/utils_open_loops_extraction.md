# `utils.open_loops.extraction`

<small>`utils/open_loops/extraction.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/open_loops/extraction.py)</small>

Bridge from a parsed notes output to the persisted open-loop payload.

**`OPEN_LOOP_EXTRACTIONS_FIELD`** = `'open_loop_extractions'`

**`OPEN_LOOP_EXTRACTIONS_COMPRESSED_FIELD`** = `'open_loop_extractions_compressed'`

**`OPEN_LOOP_EXTRACTIONS_VERSION`** = `1`

**`OPEN_LOOP_LIST_FIELDS`** = `('delegated_by_user', 'commitments_by_others', 'observed_issue_or_blocker')`


## Functions

### `extraction_payload(output: Any) -> Optional[dict[str, Any]]`

The persistable open-loop payload from one parsed notes output.

Returns None when nothing was extracted; the caller writes an explicit
null in that case so a reprocess clears stale extractions.

### `capture_into_sink(output: Any, sink: Optional[dict[str, Any]]) -> None`

Record one fresh notes parse on the mutable sink the pipeline owns.

No-op when the sink is None or the parsed schema carries no open-loop
fields (switch off), so dedupe reuse, quiet-minimum and flag-off paths
leave the stored field untouched instead of wiping it. A fresh parse that
found nothing records None, which the pipeline persists as an explicit
clearing null.

## Internal functions

### `_carries_open_loop_fields(output: Any) -> bool`
