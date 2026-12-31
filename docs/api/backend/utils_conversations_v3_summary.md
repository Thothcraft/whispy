# `utils.conversations.v3.summary`

<small>`utils/conversations/v3/summary.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/summary.py)</small>

On-open Standard notes through the existing prompt/pipeline seam.

Section events use the chat line protocol. Only a complete, revision-fenced
result is stored; cancellation releases the same lease as background notes.

**`_LIVE_UNAVAILABLE`** = `'error: {"detail":"live_recap_unavailable"}\n\n'`


## Functions

### `fresh(row)`

### `needs_open_reconcile(row)`

### `summary_eligible(row)`

### `done(row)`

### `write(uid, row, emit)`

### `section_frame(markdown: str) -> str`

One streamed section in the chat SSE framing: newlines travel as __CRLF__, which the app decodes.

### `paid_notes_refused(uid, row)`

The custom-STT allowance that process_conversation applies before Omi-paid notes.

### `async prepare(uid, row, *, live = False, observation: recap_telemetry.RecapObservation | None = None)`

### `async stream(uid: str, row: dict[str, Any], *, token = None, live = False, observation: recap_telemetry.RecapObservation | None = None)`

## Internal functions

### `_record(observation: recap_telemetry.RecapObservation | None, outcome: str) -> None`

### `async _wake_created(uid)`

The builder drain delivers the created fanout; a lost wake waits for the owner's next reconcile.
