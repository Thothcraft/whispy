# `database.capture_coverage`

<small>`database/capture_coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/capture_coverage.py)</small>

Bounded committed-frame ledger. One document/track serializes racing writers.

No clients are created at import time. Bounds reject new evidence rather than
coalescing a gap or evicting evidence and pretending it was committed.

**`MAX_RECORDS`** = `256`

**`MAX_INTERVALS`** = `2048`

**`MAX_DOCUMENT_BYTES`** = `600000`

**`MAX_SHARED_RECORDS`** = `16`


## Functions

### `key_payload(key: CaptureKey) -> dict`

### `reference(client: Any, uid: str, key: CaptureKey) -> Any`

### `merge_record(document: dict, key: CaptureKey, rec: CoverageRecord) -> dict`

Pure transaction body, also used by strict transaction tests.

### `read(uid: str, key: CaptureKey) -> list[CoverageRecord]`

### `record(uid: str, key: CaptureKey, rec: CoverageRecord) -> None`

### `record_shared(uid: str, key: CaptureKey, *, primary_id: str, secondary_id: str, group_id: str, fingerprints: dict[str, str], window: dict, firestore_client = None) -> bool`

Alias only already-committed secondary frames to confirmed primary speech.

The owner window, exact secondary capture key and both immutable transcript
fingerprints form the proof. No wall-to-frame extrapolation or reservation.
Read every fence and ledger document before writing, including on retries.

### `read_shared(uid: str, key: CaptureKey, *, firestore_client = None) -> list[CoverageRecord]`

Bounded point reads revalidate a shared window before returning receipts.

## Internal functions

### `_records(document: dict) -> list[CoverageRecord]`

### `_client() -> Any`

### `_shared_current(rows: dict, evidence: dict) -> bool`

A separated, edited, deleted or re-elected group cannot release custody.
