# `database.transcript_pointer`

<small>`database/transcript_pointer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/transcript_pointer.py)</small>

Transcript pointer codec and two-phase Firestore/lake boundary.

The transactional snapshot chooses the content-addressed reference; IO happens
only after an unloaded attempt has aborted. Oversized candidates are uploaded
before retrying the entire transaction against a fresh source snapshot.

**`MAX_MEMO_DECODED_BYTES`** = `64 * 1024 * 1024`


## class `TranscriptPointerError(Exception)`

A lake transcript cannot be resolved safely.

## class `TranscriptPointerFetchError(TranscriptPointerError)`

Retryable pointer IO failure; never interpret as empty speech.

## class `TranscriptBlobAbsent(TranscriptPointerError)`

Deleted object.

## class `TranscriptShredded(TranscriptPointerError)`

Destroyed space key.

## class `TranscriptPointerUnloaded(TranscriptPointerError)`

### `__init__(self, uid, pointer)`

## class `TranscriptUploadRequired(TranscriptPointerError)`

Abort before writing; the owning boundary uploads outside Firestore.

### `__init__(self, uid, conversation_id, plaintext, source_digest)`

## class `TranscriptMemoBudgetExceeded(TranscriptPointerFetchError)`

Retryable operation memory limit; never evict a required read silently.

## class `_DecodedMemo(TTLCache)` *(internal)*

Both 32 entries and 64 MiB, with the same plaintext TTL.

### `__init__(self)`

### `check_budget(self, key, value)`

### `__setitem__(self, key, value)`

## class `_Memo` *(internal)*

Decorators: `dataclass`

- **`owner`** = `tuple`
- **`decoded`** = `TTLCache`
- **`uploaded`** = `TTLCache`
- **`resolved`** = `set`

## class `TranscriptSegmentsDecodeError(ValueError)`

The stored transcript field cannot safely authorize a segment merge.

## Functions

### `clear_memo() -> None`

Release plaintext, including at the end of an owning operation/test.

### `preload_pointer(uid, pointer) -> None`

### `resolve_pointer(uid: str, pointer: Mapping) -> list`

### `conversation_allows_offload(conversation: Mapping, current: Mapping | None = None) -> bool`

Private/unknown visibility, tombstones and locked content stay inline.

### `offload_or_inline(uid, conversation_id, segments: list, protect: Callable, *, conversation_state: Mapping, current_state: Mapping | None = None, prepare_segments: Callable | None = None) -> bytes | str | dict`

### `run_preloaded_operation(operation, *args, **kwargs)`

Also supports transaction owners (e.g. ledger) with their own runner.

### `run_preloaded_transactional(client, fn, *args, **kwargs)`

### `offload_inline_transcript(uid, conversation_id, *, firestore_client = None, expected_sha256 = None) -> bool`

C3 primitive: upload first, then swap only the exact version just read.

Failure leaves a readable inline document. No error here may turn a committed
domain transaction into a reported failure.

### `decode_stored_transcript(uid: str, raw_segments: Any, compressed: bool, *, require_decryption: bool = False) -> List[Any]`

Decode a stored ``transcript_segments`` blob, raising when it cannot be read.

The read path swallows decode failures into an empty list, which is safe for
rendering but unsafe for a caller deciding whether a conversation is empty
or whether a client projection may bind to it. Binding is authorization,
not display: an unreadable blob must not become ``[]``.

## Internal functions

### `_decoded_bytes(value)`

### `_owner()`

### `_memo() -> _Memo`

### `_ref(uid, pointer)`

### `_memo_key(uid, ref)`

### `_consent_stamp(uid) -> object_lake.ConsentStamp`

### `_source_digest(segments)`

### `_upload_candidate(uid, conversation_id, plaintext, source_digest, *, cache_decoded = False)`

### `_require_segment_list(parsed: Any) -> List[Any]`
