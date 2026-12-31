# `utils.sync.capture_end`

<small>`utils/sync/capture_end.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/capture_end.py)</small>

End-of-recording proof for uploaded audio. Pure policy and content-free metrics.

Owns: the shape of the phone's end marker, the rule that turns a marker into
proof that a recording's speech has fully landed, and the upload trace header.
The marker lets full processing start without the arrival-quiet wait; it never
changes custody, and a marker that proves nothing leaves the quiet rule as is.
A batch-owned live record needs no marker: the server's own seal is its proof.

Lifecycle: ops kill switch ``SYNC_UPLOAD_WATERMARK_ENABLED``, default on; owner
lifecycle-owner (SCA-1766); review 2026-12-14.

**`FIELD`** = `'capture_end'`

**`TOLERANCE_SECONDS`** = `5.0`

**`HOLD_FIELD`** = `'sync_processing_hold'`

**`LEDGER_TRANSCRIBED`** = `'transcribed'`

**`UNITS_SETTLED_FIELD`** = `'units_settled_seal_at'`

**`CLOCK_END_MATCH_SECONDS`** = `1.0`

**`MAX_CLOCK_SPAN_SECONDS`** = `7 * 86400`

**`CLIENT_END_TYPES`** = `{'user_initiated': 'user_initiated', 'silence_backstop': 'silence_backstop', 'disconnect': 'unknown'}`

**`TRACE_GATES`** = `frozenset('none rate_limited auto_upload_off background retries_exhausted in_flight offline server_hold other'.split())`


## Functions

### `enabled() -> bool`

### `silence_seconds() -> int | None`

Phone-side silence timer, or ``None`` to tell phones not to send silence ends.

``SYNC_CAPTURE_END_SILENCE_SECONDS``: default 120, clamped to 60..1800;
``0``, a malformed value or the kill switch withdraws it.

### `record_received(end_type: str, outcome: str) -> None`

### `normalize(*, end_type: str, last_speech_at: float | None, end_decided_at: float, sent_at: float, pending_wals: int, received_at: float) -> dict[str, Any]`

The stored marker, or ``ValueError`` for a marker no honest phone sends.

``last_speech_at`` and ``end_decided_at`` stay on the device clock. Recorded
time on the conversation is on that clock too unless the upload was shifted
onto the server clock, and ``proof`` undoes that recorded shift, so the
comparison is always phone clock against phone clock. ``last_speech_at`` is ``None`` when the phone detected no speech;
it is stored as ``None`` and such a marker can type the end but never prove
it. ``end_at`` is the end instant mapped to server time through the
send/receive offset, clamped so a fast phone clock cannot place the end in
the future. ``end_observed_at`` is when the server learned of it.

### `proof(row: Mapping[str, Any], marker: Mapping[str, Any] | None) -> str`

Whether ``marker`` proves every spoken second of the recording is on ``row``.

``proven`` needs all three: the phone has no file left to upload; the
content assigned to the row reaches the phone's last speech; and nothing on
the row is later than the end, which would mean the recording resumed and
this marker describes an earlier stop. A marker with no speech time
(``no_speech_clock``) cannot show the content has landed, since an accepted
upload is not yet a transcript, so it never proves anything.

### `seal_barrier(row: Mapping[str, Any]) -> str | None`

The row-only half of ``seal_proof``: ``None`` when the row itself allows a seal proof.

A completed ``batch_live_v1`` row whose record barrier is closed (not
partial, no open or failed upload), with record text projected and no notes
yet. A projected revision means at least one unit landed, not all of them.

### `units_settled(row: Mapping[str, Any]) -> bool`

Whether projection marked every unit of the row's latest seal landed or held for recovery.

``ProjectionStore.hold_for_quarantine`` stamps the seal it saw
(``record_sealed_at``) under ``UNITS_SETTLED_FIELD`` in the hold state when
each unit is either projected or quarantined. A reseal moves
``record_sealed_at``, so an older stamp proves nothing.

### `seal_proof(row: Mapping[str, Any], ledger: Mapping[str, Any] | None) -> str`

Whether the server's own seal proves this row's first notes need not wait.

A batch-owned live recording reaches the server over the live socket, so
the server knows it ended without any phone marker. Its transcript is
projected one unit (up to an hour of audio) at a time, so ``proven`` also
needs every unit landed: the capture's lifecycle ledger (``ledger``,
``database.pipeline_ledger``) is advanced to ``transcribed`` only when the
record's whole projection completes, and that transition must not predate
the latest seal (``record_sealed_at`` moves on reseal; the ledger never
moves back). The seal says nothing about a pendant or phone copy that is
still uploading, so it proves the first notes only: content that lands
after them keeps the quiet wait and the one late run.

A unit whose transcription failed waits in quarantine for recovery (about
an hour in production) and keeps the whole projection open. Once every
other unit landed (``units_settled``) the result is ``units_held``: the
first notes use the landed units, and the recovered unit later counts as
late content.

### `record_proof(result: str) -> None`

### `parse_trace(header: str | None, *, received_at: float) -> tuple[str, float] | None`

``sealed=<epoch>;first=<epoch>;gate=<label>;attempts=<n>`` to ``(gate, seconds)``.

Measurement only. Anything malformed is dropped, never an upload error.

### `observe_trace(header: str | None, *, received_at: float) -> None`

## Internal functions

### `_collector(kind: Any, name: str, doc: str, labels: list[str], **kwargs: Any) -> Any`

### `_received() -> Counter`

`@cache`

### `_proof() -> Counter`

`@cache`

### `_seal_to_accept() -> Histogram`

`@cache`

### `_number(value: Any) -> float | None`

### `_seconds(value: Any) -> float`
