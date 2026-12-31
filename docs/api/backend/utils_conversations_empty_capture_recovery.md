# `utils.conversations.empty_capture_recovery`

<small>`utils/conversations/empty_capture_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/empty_capture_recovery.py)</small>

Fail-closed operator decisions for empty, dead-lettered captures.

No clients, providers or credentials are constructed here. The adapter supplies
the repository transcript codec and whole-document update-time compare-and-set.
Every decision and outcome is a closed label, safe for aggregate-only output.

**`OPERATION`** = `'empty-capture-recovery-v1'`

**`MARKER`** = `'capture_empty_recovery'`

**`ROW_FIELDS`** = `('status', 'finalization_status', 'discarded', 'deleted', 'sync_merged_into', 'structured', 'user_title', 'transcript_se`

**`_MINIMUM_TITLE`** = `re.compile('Recording(?: · (?:[0-2]?\\d:[0-5]\\d(?: [AP]M)?))?\\Z')`

**`_EDIT_FIELDS`** = `('user_title', 'has_transcript_corrections', 'transcript_correction_overlay', 'manual_speaker_assignments', 'sync_releva`

**`STOP_OUTCOMES`** = `frozenset({'claim_commit_unproven', 'fill_commit_unproven', 'hide_commit_unproven', 'undo_commit_unproven', 'ledger_prep`


## class `Observed`

Private in-memory row; never serialize this object to an operator report.

Decorators: `dataclass`

- **`uid`** = `str`
- **`conversation_id`** = `str`
- **`row`** = `dict[str, Any]`
- **`revision`** = `Any`
- **`trigger`** = `str`
- **`requires_byok`** = `bool | None`
- **`recovery_jobs`** = `tuple[str, ...]`
- **`privacy_generation`** = `int | None`
- **`rejection`** = `str | None`

## class `Changed(Exception)`

The whole-document update-time precondition lost; no blind retry.

## class `MutationUncertain(Exception)`

A submitted write has no conclusive receipt; stop without a retry.

## class `AuthorityBlocked(Exception)`

A current privacy or payer fence forbids the operation.

## Functions

### `duration_seconds(row: dict[str, Any]) -> float | None`

### `classify(observed: Observed, decode: Callable) -> str`

### `speech_bucket(seconds: float) -> str`

### `row_digest(row: dict[str, Any]) -> str`

### `reprocess_one(observed, *, decode, encode, cas, transcribe, speech_seconds = None) -> str`

Claim once before paid STT, then fill only the unchanged empty row.

``cas(observed, patch)`` returns its new revision or raises Changed. A crash
or uncertain provider reply leaves a claim, which subsequent runs report
as already_attempted. Automatic retries can never duplicate paid work.
Titles and every other content field are outside both write masks.

### `hide_one(observed, speech_seconds, *, decode, cas, ledger, converge = None) -> str`

### `undo_one(observed, entry, *, cas, converge = None) -> str`

Restore only this ledger's discard. Never revive a deletion or user edit.

## Internal functions

### `_converge(observed, converge)`
