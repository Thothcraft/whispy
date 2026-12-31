# `database.candidate_integration_outbox`

<small>`database/candidate_integration_outbox.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/candidate_integration_outbox.py)</small>

Candidate integration outbox: claim, complete, list, redrive, and malformed dead-letter.

**`CANDIDATE_INTEGRATION_OUTBOX_COLLECTION`** = `'candidate_integration_outbox'`

**`CANDIDATE_INTEGRATION_POLICY`** = `QueuePolicy(max_attempts=5, base_backoff_seconds=30, max_backoff_seconds=1800)`

**`CANDIDATE_INTEGRATION_LEASE_SECONDS`** = `300`

**`PROVIDER_ATTEMPT_NOT_SENT`** = `'not_sent'`

**`PROVIDER_ATTEMPT_DEFINITE_ERROR`** = `'definite_error'`

**`PROVIDER_ATTEMPT_IN_DOUBT`** = `'in_doubt'`

**`PROVIDER_ATTEMPT_ACCEPTED`** = `'accepted'`

**`PROVIDER_ATTEMPT_RETRY_SAFE`** = `frozenset({PROVIDER_ATTEMPT_NOT_SENT, PROVIDER_ATTEMPT_DEFINITE_ERROR})`

**`SWEEP_CURSOR_COLLECTION`** = `'candidate_integration_sweep_state'`

**`SWEEP_CURSOR_DOCUMENT`** = `'cursor'`

**`SWEEP_METADATA_FIELDS`** = `('account_generation', 'attempt_count', 'available_at', 'candidate_id', 'claimed_at', 'created_at', 'export_platform', '`

**`ABANDON_REASONS`** = `frozenset({'stale_abandoned', 'generation_mismatch', 'missing_created_at', 'in_doubt'})`

**`_ACTION_ITEMS_COLLECTION`** = `'action_items'`


## class `_DocumentPath` *(internal)*

### `__init__(self, path: str)`

## class `_ClaimApply` *(internal)*

### `__init__(self, lease_token: Optional[str] = None, exported_task_id: Optional[str] = None) -> None`

## Functions

### `recorded_export_action_fields(*, now: datetime, external_task_id: str, export_platform: Any = None) -> dict[str, Any]`

Action-item fields a successful cloud create writes, without ``updated_at``.

``update_action_item`` stamps ``updated_at`` itself. A transaction that writes
the task directly must add that timestamp to the returned dict.

### `claim_candidate_integration_dispatch(uid: str, candidate_id: str, *, account_generation: int, now: Optional[datetime] = None, lease_seconds: int = CANDIDATE_INTEGRATION_LEASE_SECONDS, firestore_client: Any = None) -> Optional[str]`

Claim a durable accepted-task integration side effect for delivery.

A row whose outcome is ``in_doubt``, or that already has an external task id,
is not claimed and is not sent to the provider. An external id marks the
existing action item exported (including ``export_platform`` when the outbox
recorded one) and completes the row. ``in_doubt`` without an id is
dead-lettered in this transaction, the same disposition the sweeper uses.
A live processing lease is left untouched. Fresh rows and rows whose outcome
is ``not_sent`` or ``definite_error`` claim as before.

### `refresh_candidate_integration_lease(uid: str, candidate_id: str, *, lease_token: str, now: Optional[datetime] = None, firestore_client: Any = None) -> bool`

Re-stamp ``claimed_at`` iff this token still owns a processing row.

Call this when a worker is about to invoke the provider, including an inline
accept job that has been queued since the original claim. A False result
means ownership was lost; the caller must not call the provider. This does
not increment ``attempt_count`` or mint a new token.

### `note_candidate_integration_provider_attempt(uid: str, candidate_id: str, *, lease_token: str, outcome: str, now: Optional[datetime] = None, firestore_client: Any = None, export_platform: Optional[str] = None) -> bool`

Record the provider attempt before the create is issued.

A crash after this write and before ``complete`` leaves ``in_doubt``, so the
sweeper will not send the create again. ``export_platform`` is the app key
of the create about to be sent, restored onto the action item if that create
is later recovered from a recorded external id.

### `complete_candidate_integration_dispatch(uid: str, candidate_id: str, *, account_generation: int, lease_token: str, succeeded: bool, now: Optional[datetime] = None, error_text: Optional[str] = None, provider_attempt_outcome: Optional[str] = None, external_task_id: Optional[str] = None, firestore_client: Any = None) -> bool`

### `redrive_candidate_integration_dead_letter(uid: str, candidate_id: str, *, account_generation: int, now: Optional[datetime] = None) -> bool`

Move a dead-lettered integration item back to ready by identity.

### `dead_letter_malformed_candidate_integration(uid: str, candidate_id: str, *, account_generation: int, error_text: str, now: Optional[datetime] = None) -> bool`

Park a malformed outbox row to dead_letter instead of retrying it forever.

### `current_task_account_generation(uid: str, *, firestore_client: Any = None) -> int`

Current task-workflow generation. A missing control document is generation 0.

### `read_candidate_integration_sweep_cursors(*, firestore_client: Any = None) -> dict[str, str]`

Last document path visited per status. Missing document means start at the beginning.

### `write_candidate_integration_sweep_cursors(cursors: dict[str, str], *, firestore_client: Any = None) -> None`

Replace the sweep cursor. One document write per pass.

### `list_candidate_integration_sweep_rows(status: str, *, limit: int = 200, firestore_client: Any = None, start_after_path: Optional[str] = None) -> tuple[list[dict[str, Any]], bool]`

One ordered page of outbox metadata. No task text and no provider call.

``status ==`` plus document-name order stays on
``candidate_integration_outbox_status_group_ascending`` because ``__name__``
is the index suffix. ``start_after_path`` continues past rows that stay in
this status. Do not add a range or a second equality: that would need a
composite index.

The bool is True when this page reached the end of the status.

### `abandon_candidate_integration_dispatch(uid: str, candidate_id: str, *, reason: str, now: Optional[datetime] = None, firestore_client: Any = None) -> bool`

Terminal metadata write. Does not read the task or call a provider.

A live 300s processing lease is left alone so this cannot clobber an in-flight attempt.

### `dead_letter_candidate_integration_generation_mismatch(uid: str, candidate_id: str, *, now: Optional[datetime] = None, firestore_client: Any = None) -> str`

Dead-letter only when the row is still on an older generation.

The control document is read in this transaction, not from a sweep cache.
Returns ``dead_letter``, ``current``, or ``skipped``.

### `complete_candidate_integration_recorded_export(uid: str, candidate_id: str, *, external_task_id: str, now: Optional[datetime] = None, firestore_client: Any = None) -> bool`

Complete a row whose provider id was already recorded. Does not call the provider.

### `list_candidate_integration_dispatches(uid: str, *, account_generation: int, limit: int = 100) -> list[dict[str, Any]]`

## Internal functions

### `_firestore(firestore_client: Any = None) -> Any`

### `_integration_outbox_ref(uid: str, candidate_id: str)`

### `_outbox_ref(uid: str, candidate_id: str, *, firestore_client: Any = None)`

### `_control_ref(uid: str, *, firestore_client: Any = None)`

### `_processing_lease_is_current(payload: dict[str, Any], now: datetime) -> bool`

### `_snapshot_dict(snapshot: Any) -> dict[str, Any]`

### `_recorded_external_task_id(payload: dict[str, Any]) -> Optional[str]`

### `_recorded_export_platform(payload: dict[str, Any]) -> Optional[str]`

### `_in_doubt_dead_letter_patch(now: datetime) -> dict[str, Any]`

Same terminal patch as ``abandon`` for reason ``in_doubt``. Does not clear a recorded id.

### `_sweep_row(snapshot: Any) -> Optional[dict[str, Any]]`
