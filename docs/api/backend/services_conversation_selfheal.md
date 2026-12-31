# `services.conversation_selfheal`

<small>`services/conversation_selfheal.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/conversation_selfheal.py)</small>

One bounded tick of the conversation self-heal sweep.

``SELFHEAL_MODE`` selects ``off | detect | nudge | heal`` (default ``off``; an
unrecognized value fails closed to ``off``). ``detect`` scans and reports
only, ``nudge`` adds the wedge pushes, ``heal`` also admits at most
``MAX_HEAL_ADMISSIONS_PER_TICK`` durable SERVER_RECOVERY finalizations.
``SELFHEAL_DRY_RUN=true`` suppresses every user-data mutation and push while
logging the action preview each row would have produced, and never advances
the persisted sweep cursor.

The optional job uses a ``status == 'in_progress'`` collection-group window;
the candidate-query lever pushes its admission cutoff into that scan. The
always-on fast reconciler retains the indexed content-bearing due window.
Both scan at most ``MAX_SCAN`` rows rotating on a Firestore CAS cursor. Every reported
count describes that scanned window, never the whole fleet.

**`SELFHEAL_MODES`** = `frozenset({'off', 'detect', 'nudge', 'heal'})`

**`STALE_AFTER`** = `timedelta(hours=2)`

**`PAGE_AGE`** = `timedelta(hours=12)`

**`PAGE_SIZE`** = `100`

**`MAX_SCAN`** = `2000`

**`MAX_ELIGIBLE_PER_TICK`** = `25`

**`MAX_HEAL_ADMISSIONS_PER_TICK`** = `10`

**`PENDING_VERIFICATION_TTL`** = `timedelta(hours=1)`

**`_ENQUEUED_ROUTES`** = `frozenset({'cloud_tasks', 'queued'})`

**`_ADMISSION_REFUSAL_REASONS`** = `frozenset({'missing', 'no_content', 'deferred', 'completed', 'dead_letter', 'terminal', 'duplicate_finalization', 'alrea`


## Functions

### `selfheal_mode() -> str`

Configured sweep mode; an unrecognized value fails closed to ``off``.

### `selfheal_dry_run() -> bool`

### `selfheal_uid_allowlist() -> frozenset[str] | None`

UID allowlist restricting nudge/heal; ``None`` when unset (detect scans all).

### `run_selfheal_tick(*, firestore_client: Any = None, now: datetime | None = None, mode: str | None = None, dry_run: bool | None = None, uid_allowlist: frozenset[str] | None = None, use_configured_uid_allowlist: bool = True, stale_after: timedelta = STALE_AFTER, content_due_scan: bool = False, scan_fn: Callable[..., dict[str, Any]] = jobs_db.scan_in_progress_conversations, cursor_getter: Callable[..., dict[str, Any]] = jobs_db.get_in_progress_content_sweep_cursor, cursor_advancer: Callable[..., bool] = jobs_db.advance_in_progress_content_sweep_cursor, request_finalization_fn: Callable[..., dict[str, Any]] = lifecycle.request_finalization, conversation_reader: Callable[[str, str], dict[str, Any] | None] | None = None, job_reader: Callable[..., dict[str, Any] | None] = jobs_db.get_finalization_job, wedge_runner: Callable[..., dict[str, int]] | None = None) -> dict[str, Any]`

Run one bounded sweep plus the wedge check; return the emitted counters.

## Internal functions

### `_emit(event: str, **fields: Any) -> None`

### `_log_action(outcome: str, *, reason: str, uid: str, conversation_id: str | None = None) -> None`

### `_row_has_content(uid: str, data: Mapping[str, Any]) -> bool`

### `_verify_pending_attempts(pending: list[dict[str, Any]], *, firestore_client: Any, conversation_reader: Callable[[str, str], dict[str, Any] | None], job_reader: Callable[..., dict[str, Any] | None] = jobs_db.get_finalization_job, counters: dict[str, Any], now: datetime, verification_refusals: list[tuple[dict[str, Any], str]] | None = None) -> list[dict[str, Any]]`

Re-check prior-tick admissions; return the still-in-flight entries.

A completed job must land on a completed, non-deleted conversation still
bound to this job id, with no transcript shrinkage and every audio id
recorded at admission still present, and rich structured output. Benign
growth (appended segments, extra audio ids) passes. Any deviation is a
refused verification — logged critical for paging — and the entry is
dropped with no re-admission; a conversation that has not reached
``completed`` stays pending only within the verification TTL. Expiry
releases verification capacity, never clears job ownership or creates a
second recovery generation. Durable job reconciliation owns replay.

### `_utc_datetime(value: Any) -> datetime | None`

### `_expire_pending(entry: dict[str, Any], reason: str, counters: dict[str, Any]) -> None`

### `_keep_or_expire_pending(entry: dict[str, Any], job: Mapping[str, Any] | None, now: datetime, remaining: list[dict[str, Any]], counters: dict[str, Any], reason: str) -> bool`

### `_refuse_verification(entry: dict[str, Any], reason: str, counters: dict[str, Any], verification_refusals: list[tuple[dict[str, Any], str]] | None = None) -> None`

### `_page_verification_refusal(entry: dict[str, Any], reason: str) -> None`

### `_evaluate_row(row: Mapping[str, Any], *, now: datetime, stale_cutoff: datetime, page_cutoff: datetime, counters: dict[str, Any]) -> str | None`

Update window counters and return the bounded eligibility reason or None.

``None`` means the row is a recovery candidate. Age is evaluated before any
transcript decode: only stale (>=2h) rows pay for the content check, and
the backlog counters describe stale content-bearing rows exclusively —
a young row or an empty stub never moves ``content_holding`` or
``oldest_age_seconds``.

### `_act_on_eligible(eligible: list[Mapping[str, Any]], pending: list[dict[str, Any]], *, mode: str, dry_run: bool, uid_allowlist: frozenset[str] | None, stale_cutoff: datetime, require_expired_recording_lease: bool = False, request_finalization_fn: Callable[..., dict[str, Any]], firestore_client: Any, counters: dict[str, Any], now: datetime) -> tuple[list[dict[str, Any]], int | None]`

Admit eligible rows in heal mode; preview or skip them otherwise.

Returns the pending-verification list to persist on the sweep cursor and
the index of the first row deferred by the admission or verification cap.
A refused row is acted on, so the cursor passes it.
