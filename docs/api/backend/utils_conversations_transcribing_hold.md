# `utils.conversations.transcribing_hold`

<small>`utils/conversations/transcribing_hold.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/transcribing_hold.py)</small>

Bounded, presentation-only wait for a completed server-batch capture's transcript.

The completion CAS stamps the server wait once. The first seal admission may
advance its presentation anchor once; readers never renew it or write status. Shared database
hydration must remain authoritative for replace_record and finalization replay;
apply project only at API exits.

**`READ_FIELDS`** = `('created_at', 'home_transcription_pending_at', 'home_transcription_deadline_at', 'record_lane_owner', 'status', 'record`


## Functions

### `transcription_presentation(deadline: datetime, *, failed: bool = False, now: datetime | None = None)`

The Episodes Home transcription labels, shared with conversation reads.

### `applies(row: Mapping[str, Any], *, stored: bool = False) -> bool`

Only stamped completed batch captures without a transcript or title qualify.

Indexed list reads omit transcript data. The batch projection receipt
prevents an omitted-but-landed transcript from becoming a placeholder.
has_content is intentionally ignored: closed raw audio sets it before STT.
Raw storage may encode even an empty transcript as bytes or encrypted text.
That blob is unknown to visibility, not proof of speech; the batch receipt
remains authoritative there. API projection runs after transcript hydration.

### `wait_started_at(row: Mapping[str, Any], *, prefix: str = 'home_transcription') -> datetime | None`

Server wait start, including old rows that retained only its deadline.

Capture end can predate offline upload by days. Creation is only a fallback
when neither pending stamp exists; updated_at and read time never renew it.

### `deadline(row: Mapping[str, Any], *, prefix: str = 'home_transcription') -> datetime`

Read-time bound heals old stamps without a write, renewal, or job lookup.

### `failed(row: Mapping[str, Any]) -> bool`

Explicit row failure receipts win over the queue wait, irrespective of age.

### `project(row: dict[str, Any], *, now: datetime | None = None, home_list: bool = False) -> dict[str, Any]`

Return a wire copy; expired/error captures stay visible as completed rows.

### `retry_pending(row: Mapping[str, Any]) -> bool`

Stored capture evidence, independent of titles and display switches.

A title (including a user title) is not transcript evidence. In particular,
Couldn't transcribe is synthesized on reads, never required in storage.
This handler receives the hydrated full row, not a slim list projection.

### `retry_wire(row: dict[str, Any], *, now: datetime | None = None) -> dict[str, Any] | None`

No model or job mutation. None asks the API to return a clear non-200.

There is no owner-click priority promotion in this pipeline. Do not turn
old audio into fresh audio or overwrite a worker's claim/backoff. A recent
first seal is enough to return the released client's processing contract.

## Internal functions

### `_utc(value: datetime | str) -> datetime`
