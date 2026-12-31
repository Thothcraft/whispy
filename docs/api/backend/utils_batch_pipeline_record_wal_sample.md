# `utils.batch_pipeline.record_wal_sample`

<small>`utils/batch_pipeline/record_wal_sample.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_wal_sample.py)</small>

One time-boxed, counts-only alignment probe for native record uploads.

**`MAX_WAL_BYTES`** = `8 * 1024 * 1024`

**`MAX_MANIFEST_TOTAL`** = `16 * 1024 * 1024`

**`MAX_PACKS`** = `6`

**`MAX_FILES`** = `20`

**`MAX_PACKETS`** = `50000`

**`_SHA256`** = `re.compile('[0-9a-f]{64}')`


## class `SampleReads`

Decorators: `dataclass`

- **`deadline`** = `ArtifactReadBudget`
- **`issued`** = `int`

### `timeout(self, ceiling: float) -> float`

## Functions

### `async observe(*, store: FirestoreStore, uid: str, cid: str, source: str, device: str | None, paths: Sequence[str], content_id: str, claims: Mapping[str, dict[str, Any]], status_code: int, has_jobs: bool) -> None`

## Internal functions

### `_try_process_slot(slot: int) -> bool`

### `_upload_packets(paths: Sequence[str], budget: ArtifactReadBudget) -> list[tuple[str, int, list[Packet]]]`

### `_first_page(bucket, prefix, page_size, budget)`

### `_page(bucket, prefix, max_entries, budget)`

### `_has_chunks(bucket, prefix, budget)`

### `_is_sha256(value: object) -> bool`

### `_manifest(bucket, uid, cid, media, listed, budget)`

### `_inventory(uid, cid, check_alternate_sources, budget)`

### `_same_sealed_capture(row: Mapping[str, Any], current: Mapping[str, Any]) -> bool`

### `_bracketed_candidates(claim: Mapping[str, Any] | None, wal: list[Packet], runs: list[list[Packet]], matches: dict[int, tuple[int, int]]) -> set[int]`

### `_offset_bucket(value: int) -> str`

### `_count(files: list[tuple[str, int, list[Packet]]], runs: list[list[Packet]], claims: Mapping[str, dict[str, Any]], check_bracketed_candidates: bool, budget: ArtifactReadBudget) -> tuple[Counter[tuple[str, str]], Counter[str]]`
