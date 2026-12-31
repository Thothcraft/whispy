# `database.no_speech_terminal`

<small>`database/no_speech_terminal.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/no_speech_terminal.py)</small>

Snapshot-fenced, reversible terminal "no speech" state for stale captures.

No decoder, content rewrite, deletion, provider or delivery call lives here.
The caller must have an approved private plan for the exact row revision and
strict-VAD evidence that the retained audio has less than ten seconds of
speech. The close keeps every byte of audio and every content field: it only
stamps the reviewed hidden terminal shape and records the prior values in a
marker so the operator undo can restore the row exactly.

The state is named ``no_speech`` in the marker. Its exit is
``restore_no_speech`` (operator undo), which restores the saved fields and
removes the marker. Nothing in this module deletes a row or an audio object.

**`MARKER`** = `'no_speech_terminal'`

**`POLICY`** = `'batch_live_no_speech_v1'`

**`STATE`** = `'no_speech'`

**`COMMITTED_REVISION_UNKNOWN`** = `'committed_revision_unknown'`

**`_FIELDS`** = `('status', 'discarded', TERMINAL_NO_DERIVED_EFFECTS_FIELD)`

**`_REFUSED_ROW_FIELDS`** = `('deleted', 'sync_merged_into', 'is_locked', 'finalization_job_id')`


## class `NoSpeechConflict(RuntimeError)`

Closed reason codes only; never include identities or content.

## Functions

### `revision(snapshot: Any) -> str | None`

### `close_no_speech(uid: str, cid: str, *, expected_revision: str, run_id: str, speech_seconds: float, audio_seconds: float, firestore_client: Any = None, expected_privacy_generation: int | None = None) -> str`

Hide one unchanged in-progress capture as the reversible no-speech terminal.

Returns the committed revision, or COMMITTED_REVISION_UNKNOWN when the SDK
omits it. The ledger can record either without raising after the hide.
An approved privacy generation, when supplied, is fenced in the write
transaction; None preserves the direct caller consent-only contract.

### `restore_no_speech(uid: str, cid: str, *, expected_closed_revision: str, run_id: str, firestore_client: Any = None) -> None`

Restore only the unchanged generation this run closed; never a later edit.

Undo restores the owner's existing row and performs no cloud admission or
audio access. Do not reapply consent gates: opting out after close must not
strand the owner's row hidden. Run, revision and closed-shape fences remain.

## Internal functions

### `_prior(row: dict[str, Any]) -> dict[str, dict[str, Any]]`

### `_close_txn(transaction: Any, client: Any, uid: str, cid: str, expected_revision: str, run_id: str, speech_seconds: float, audio_seconds: float, now: datetime, expected_privacy_generation: int | None = None) -> None`

### `_restore_txn(transaction: Any, client: Any, uid: str, cid: str, expected_closed_revision: str, run_id: str) -> None`
