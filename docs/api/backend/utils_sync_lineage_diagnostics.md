# `utils.sync.lineage_diagnostics`

<small>`utils/sync/lineage_diagnostics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/lineage_diagnostics.py)</small>

Shared first-exclusion classification for recording-lineage candidates.

``recording_lineage._generations`` filters candidate rows and the no-rows
recording-id probe explains why one specific row could not be returned, so both
must classify the same way. This one pure classifier returns fixed tokens only —
never ids, field values, transcript text or exception messages — so emitted
diagnostics can never disagree with the filter or leak user data.

**`EXCLUSION_PRECEDENCE`** = `('dropped_invalid', 'dropped_unstamped', 'dropped_deleted', 'dropped_source', 'dropped_device', 'dropped_lock', 'dropped`


## Functions

### `classify_generation_row(row: Mapping[str, Any], *, origin_id: str, source: Any, client_device_id: Any, is_locked: bool) -> Optional[str]`

The first lineage-filter stage that rejects ``row``, or None when it is a candidate.

``source``/``client_device_id``/``is_locked`` are the already-normalized
upload values; the row is compared against them field by field.

### `probe_token(row: Optional[Mapping[str, Any]], *, origin_id: str, source: Any, client_device_id: Any, is_locked: bool) -> str`

Classify the exact recording-id probe row into the fixed ``id_probe`` token set.

A document read that found no row reports ``missing`` — that only says the
document is absent at read time (a write race or a row that never existed);
it says nothing about why the lineage query returned no candidates.
