# `utils.batch_pipeline.record_retained_ack`

<small>`utils/batch_pipeline/record_retained_ack.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_retained_ack.py)</small>

Option A: prove the server holds a byte-exact durable copy of an upload's WAL.

David's custody ruling (2026-11-08): once every sample of an upload's WAL is
held server-side byte for byte, the upload is answered with the existing
covered 200 and the phone may release those WALs, so its drain advances past a
closed record's first 300 s batch. This module is only the proof; the gap-fill
entry decides whether it runs and the caller sends the response.

Proof rules (fail closed on anything else):
- Re-list ``chunks/{uid}/{cid}/`` with the raw archive required; nothing
  in memory from the fill counts.
- Only lossless sources count: single-chunk ``.bin``/``.enc`` objects whose PCM
  is 16 kHz. Opus, batch packs and raw-live captures never count.
- Each counted object lives in the private-cloud-sync or derived audio bucket
  (neither has a delete lifecycle rule on chunks/) and is read pinned to its
  listed generation.
- Every WAL sample, decoded one file at a time (once, before the fill: decoding
  consumes the uploaded files), must equal the sample at the
  same capture time in at least one counted object, and lie inside the record's
  ``[started_at - 1 s, finished_at + 1 s]`` window.
Logs and metrics carry only hashed keys and closed vocabularies.

**`RATE`** = `16000`

**`GRID_TOLERANCE`** = `0.01`

**`MAX_LOSSLESS_OBJECTS`** = `128`

**`RETAINED_ACK_TOTAL`** = `Counter('omi_record_retained_ack_total', 'Option A byte-exact retained-copy proofs by outcome (dark unless RECORD_RETAIN`


## Functions

### `lossless_source(chunk: dict) -> bool`

### `prove(uid, conversation_id, wal, client, *, finish, started) -> str`

Return 'acked' or a closed refusal; read-only. ``wal`` is the decoded upload.

### `report(outcome: str, record: str) -> str`

## Internal functions

### `_pcm(wav: bytes) -> bytes`

### `_wal_units(units)`

### `_held(uid, conversation_id, chunks, client, low, high)`

Counted lossless objects overlapping [low, high): (start, pcm), plus lossy spans.

### `_matching(held, wal) -> int`

Leading samples of equal-length ``held`` and ``wal`` that are byte-equal.

### `_covering(held, at)`

Objects holding the sample at ``at`` on its grid, as (offset_samples, pcm).
