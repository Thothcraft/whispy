# `utils.batch_pipeline.record_gap_fill`

<small>`utils/batch_pipeline/record_gap_fill.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_gap_fill.py)</small>

Fill a closed record's missing retained tail from its owner's WAL (dark by default).

A closed record whose retained audio under ``chunks/{uid}/{cid}/`` is empty or
stops before ``finished_at`` can never pass ``validate_record_tail``, and its
pending obligation has no TTL. The owner's phone still holds that audio, but its
upload only reaches ``record_jobs_missing`` and keeps the WAL. Neither side
moves. This writes the WAL audio for the missing span as new, tagged,
create-only retained objects, so the drain's next normal admission pass can
admit the record. Admission, the GPU path and projection are unchanged.

Custody rules:
- Only the owning device's upload reaches the caller (owner context checked),
  only for a closed record with no record jobs, and only once its row has been
  settled for ``CLOSED_MIN_SECONDS``.
- Nothing before the retained end (admission's own walk) or after
  ``finished_at + FINISH_SLACK_SECONDS`` is written, so a fill never overlaps
  retained audio and retained audio stays authoritative for every span it has.
- Writes are create-only at keys no other writer produces
  (``gap_fill_chunk_path``); nothing is ever overwritten or deleted.
- The fill holds the record_pending job's drain lease while it writes, so
  drain admission cannot list retained audio mid-fill; a post-write recheck
  under the same lease reports ``raced`` if admission moved the job anyway.
- Logs and metrics carry only hashed keys and closed vocabularies.

**`RATE`** = `16000`

**`TAIL_TOLERANCE_SECONDS`** = `0.1`

**`RENDITION`** = `'gap-fill-v1'`

**`OUTCOMES`** = `frozenset({'written', 'skipped_gate', 'skipped_recent', 'skipped_marker', 'skipped_no_pending', 'skipped_retained', 'ski`

**`ACKABLE`** = `frozenset({'written', 'skipped_no_gap', 'skipped_no_audio', 'skipped_marker'})`

**`GAP_FILL_TOTAL`** = `Counter('omi_record_gap_fill_total', 'Closed-record gap fills from the owner WAL by outcome (dark unless RECORD_GAP_FILL`


## class `LeaseLapsing(Exception)`

The write deadline passed before a piece could start uploading.

## Functions

### `gap_fill_chunk_path(uid: str, conversation_id: str, timestamp: float, protection_level: str) -> str`

Key of a phone-WAL gap-fill object; no other writer can produce it.

Every other ``chunks/`` writer names objects with a 3-decimal timestamp
(``{ts:.3f}.opus``/``.enc``/``.bin`` and ``{a:.3f}-{b:.3f}.batch.*``). Six
decimals can never equal one of those names, so a later pusher or sync
upload never targets (or overwrites) a gap-fill object, and a gap-fill write
never targets theirs. The suffix is lossless PCM16 (``.bin``/``.enc``),
which admission and playback already decode.

### `gap_fill_bucket(uid: str, client = None)`

The bucket ``upload_audio_chunk`` would use; both are listed and admitted.

### `create_gap_fill_chunk(pcm: bytes, uid: str, conversation_id: str, timestamp: float, protection_level: str, metadata: dict, *, bucket, deadline: float | None = None) -> str | None`

Create-only write of one gap-fill PCM16 object; None if the key exists.

Unlike ``upload_audio_chunk`` there is no overwrite fallback: an existing
object at the key always wins and this write is skipped. Raises
``LeaseLapsing`` if the write deadline passed while waiting on the gate.

### `wav_pcm(wav: bytes) -> bytes`

### `retained_end(uid, conversation_id, chunks, client, key) -> float | None`

Admission's own retained walk; the end of its last unit, None with no chunks.

### `source_units(paths)`

Decode each WAL file on its own, in capture order.

``decode_units`` joins files up to 30 s apart with zero PCM. Here that
silence would hide a real hole from the contiguity check, so the fill
sees every source-file gap.

### `async run_gap_fill(*, uid, conversation_id, paths, wal_content_id, store) -> tuple[str | None, bool]`

Serving entry: gates on the database pool, audio work on the storage pool.

Returns (fill outcome, acked); (None, False) while the switch is off.
Never raises. ``acked`` is True only when option A proved a byte-exact
durable copy of every WAL sample after a clean fill; the caller then
answers the covered 200, otherwise the same 503 as before.

### `fill_closed_record_gap(*, uid: str, conversation_id: str, row: dict, paths: list[str], wal_content_id: str, store, now: float | None = None, storage_client = None, bucket = None, protection_level: str | None = None, on_written = None) -> str | None`

Synchronous composition of the same phases, with injectable storage.

Returns the fill outcome; with option A on, 'acked' replaces an ackable
outcome whose proof passed. ``on_written`` (tests) runs after the write
and before the post-write recheck.

## Internal functions

### `_epoch(value) -> float | None`

### `_seconds_bucket(seconds: float) -> str`

### `_decoded(paths)`

### `_write_window(uid, conversation_id, source, lower, upper, anchor, tolerance, protection_level, metadata, bucket, deadline = None)`

Write WAL PCM inside [lower, upper) create-only, contiguous from ``anchor``.

Returns (written, collisions, seconds, gapped); a create collision ends
the write. Admission checks only the
final end, so a fill that skipped ahead would let a record admit with a
hole the drain could never fill again. Writing stops at the first WAL
sample more than ``tolerance`` after the audio already held (the retained
end or the previous written piece); a later upload continues from there.

### `_gates(uid, conversation_id, row, record, segment, wal, store, now)`

Row, job, privacy and marker gates; Firestore/Redis only, no audio read.

Returns (refusal, lease): refusal None proceeds to the storage phase, and
a non-None lease must be settled by the caller whatever happens next.

### `_settle(uid, conversation_id, segment, store, lease) -> bool`

Post-write recheck and lease release in one transaction.

True only if privacy still allows the record and the job is still
record_pending under this fill's lease, so no admission ran mid-fill. The
lease is then released (the row is due at once); otherwise it is left to
whoever moved it.

### `_write(uid, conversation_id, row, paths, record, wal, storage_client, bucket, protection_level, deadline = None, units = None)`

Storage phase: admission's retained walk, then the clipped create-only write.

``units`` is the upload already decoded for option A; otherwise the WAL
files are decoded lazily (decoding consumes them).

### `_keys(uid, conversation_id, wal_content_id)`

### `_report(outcome: str, record: str, seconds: float) -> str`

### `_fresh_row(store, uid, conversation_id)`

The whole conversation row with its Firestore revision as ``updated_at``.

The caller's row may be a field-masked provenance read or a raw
``to_dict()`` without the revision; the gates need neither gap.

### `_ack(uid, conversation_id, row, paths, units, record, store, storage_client) -> bool`

Option A proof after a clean fill; privacy is re-checked after the read.
