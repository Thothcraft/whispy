# `database.capture_speech`

<small>`database/capture_speech.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/capture_speech.py)</small>

Single-snapshot immutable transcript reads for deterministic capture grouping.

## class `_DecodeRejected(Exception)` *(internal)*

## Functions

### `decode_capture_segments(uid, raw, compressed)`

Bound stored input and decompressed output before parsing the storage JSON.

Same bytes/hex-encrypted/list formats as the verified canonical decoder.
Only immutable text/timing/alignment survive; no speaker or correction reads.

### `get_shared_speech_snapshot(uid: str, conversation_id: str, *, firestore_client = None)`

Never project mutable correction overlays or perform their additional reads.

Corrected captures retain their metadata and abstain before decoding. The
matcher and commit guard both reject corrections, including concurrent edits.

## Internal functions

### `_bounded_segments(segments)`
