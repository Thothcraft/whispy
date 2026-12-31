# `database.pipeline_ledger`

<small>`database/pipeline_ledger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/pipeline_ledger.py)</small>

Write-only, fail-open in-flight ledger for the capture pipeline.

One document per capture under ``users/{uid}/pipeline_ledger/{capture_id}``.
The ledger is a measurement surface: it never serves a read path, never gates a
transition, and a ledger failure must never fail the real write. The stage
table, transition rules and document shape are plain data, so the contract can
move to Postgres without changing callers.

:func:`advance` runs its own Firestore transaction *after* the real transition
commits and catches every error. The trade-off is explicit: the ledger is not
atomic with the real transition, so a crash between the two loses that row; the
independent admission counter makes the loss visible. The ledger transaction
reads the document before writing it, so concurrent writers are serialized by
Firestore's optimistic concurrency (a CAS fence). The document never stores
titles, transcript or overview text, audio paths, secrets or raw content;
``owner_key`` is a truncated hash for distinct-user counts only.

**`SCHEMA_VERSION`** = `1`

**`COLLECTION`** = `'pipeline_ledger'`

**`MAX_TRANSITIONS`** = `16`

**`DEFAULT_TERMINAL_TTL_SECONDS`** = `93600`

**`MAX_TERMINAL_TTL_SECONDS`** = `7 * 86400`

**`NONTERMINAL_TTL_SECONDS`** = `MAX_TERMINAL_TTL_SECONDS`

**`DEFAULT_WINDOW_LIMIT`** = `5000`

**`END_TYPES`** = `frozenset({'user_initiated', 'jev_initiated', 'silence_backstop', 'unknown'})`

**`SPEECH_BASES`** = `frozenset({'vad', 'transcript', 'unknown'})`

**`REASONS`** = `frozenset('capture_started sealed transcribed noted done no_speech noise upload_failed privacy deleted timeout provider `

**`FAILURE_REASONS`** = `frozenset('no_speech noise upload_failed privacy deleted timeout provider empty_output other'.split())`

**`TERMINAL_STAGES`** = `frozenset({DONE, NO_SPEECH, NOISE})`

**`STAGE_RANK`** = `{CAPTURING: 0, SEALED: 1, TRANSCRIBED: 2, NOTED: 3, DONE: 4}`

**`REOPEN_STAGES`** = `frozenset({TRANSCRIBED, NOTED, DONE})`

**`_ADMIT`** = `_metric('omi_pipeline_ledger_admit_total', Counter, 'Captures that entered the ledger pipeline.')`

**`_WRITE`** = `_metric('omi_pipeline_ledger_write_total', Counter, 'Ledger write outcomes.', ('outcome',))`

**`_WRITE_FAILURES`** = `_metric('omi_pipeline_ledger_write_failures_total', Counter, 'Ledger write failures by bounded reason.', ('reason',))`

**`_ROWS`** = `_metric('omi_pipeline_ledger_rows', Gauge, 'Process-local ledger rows by stage.', ('stage',))`

**`_TRANSITION`** = `_metric('omi_pipeline_ledger_transition_total', Counter, 'Accepted ledger stage transitions.', ('from', 'to'))`

**`_UNKNOWN_END`** = `_metric('omi_pipeline_ledger_unknown_end_type_total', Counter, 'Terminal ledger rows whose end type is unknown.')`

**`_END`** = `_metric('omi_pipeline_ledger_end_total', Counter, 'Capture ends recorded on the ledger.', ('end_type',))`

**`_STAGE_SECONDS`** = `_metric('omi_pipeline_ledger_stage_seconds', Histogram, 'Time spent in a ledger stage before its next transition.', ('st`

**`END_TYPE_RANK`** = `{'unknown': 0, 'silence_backstop': 1, 'jev_initiated': 2, 'user_initiated': 3}`

**`SUMMARY_RECEIPT_REASONS`** = `frozenset({'summary', 'accept_unknown'})`

**`CENSUS_FIELDS`** = `('schema_version', 'owner_key', 'stage', 'entered_at', 'deadline_at', 'attempt', 'reason', 'end_type', 'end_at', 'end_ob`


## class `StageRule(NamedTuple)`

One nonterminal stage: how long it may sit and which stage it exits to.

- **`deadline_seconds`** = `int`
- **`exit_stage`** = `str`

## class `Plan(NamedTuple)`

The next ledger document, or why no write is needed.

- **`doc`** = `dict[str, Any] | None`
- **`outcome`** = `str`

## class `LedgerWindowTruncated(RuntimeError)`

The bounded ledger window hit its row limit; callers must fail closed.

## Functions

### `is_terminal(stage: str) -> bool`

### `failed_stage(reason: str | None) -> str`

Bounded low-cardinality failure terminal; unknown reasons collapse to ``other``.

### `stage_label(stage: str) -> str`

Metric label: failure reasons never become their own series.

### `bounded_reason(reason: Any) -> str`

Closed vocabulary; arbitrary text and user errors collapse to ``other``.

### `owner_key(uid: str) -> str`

Truncated hash for distinct-user counts; never the raw uid.

### `terminal_ttl_seconds() -> int`

Terminal retention, clamped to the C2 census floor and the 7-day ceiling.

### `plan_advance(existing: Mapping[str, Any] | None, stage: str, *, now: float | None = None, reason: str | None = None, end_type: str | None = None, end_at: Any = None, last_speech_at: Any = None, quiet_due_at: Any = None, revision: int | None = None, reopen: bool = False, speech_seconds: Any = None, has_speech: bool | None = None, speech_basis: str | None = None, home_ready_at: Any = None, episode_done_at: Any = None) -> Plan`

Pure transition plan. Never raises for a legal stage name.

``duplicate`` means the capture is already at this stage (safe to call
repeatedly). ``stale`` means a supplied revision is not newer than the
stored one. ``illegal`` means a backward or unknown transition.
``terminal`` means the capture already reached a terminal and cannot move
again without an explicit, higher-revision re-open.

### `observe_admission() -> None`

Independent coverage denominator; never coupled to a ledger write.

### `observe_seal_failure(error: BaseException) -> None`

A post-commit observation failed; the authoritative seal stays successful.

### `ledger_ref(client: Any, uid: str, capture_id: str) -> Any`

### `source_revision(snapshot: Any) -> int`

Ordered, persisted source revision from a Firestore snapshot's update_time.

### `plan_end(existing: Mapping[str, Any] | None, *, end_type: str, end_at: Any, end_observed_at: Any = None, last_speech_at: Any = None, now: float | None = None) -> Plan`

Set the end fields on an existing row without moving its stage.

``end_at`` is when the end condition became true on the decider's clock,
mapped to server time; ``end_observed_at`` is when the server learned of it.
A row that does not exist is not created: the stage writers own admission.
A later end replaces an earlier one of the same or lower rank, which is how
a resumed recording's new end supersedes the old.

### `record_end(uid: str, capture_id: str, *, end_type: str, end_at: Any, end_observed_at: Any = None, last_speech_at: Any = None, firestore_client: Any = None) -> bool`

Best-effort, fail-open write of the end fields in the ledger's own transaction.

### `summary_stages(receipt: Mapping[str, Any] | None) -> tuple[str, ...]`

Ledger stages a committed summary receipt proves, in order.

A present first durable summary is the Home-ready point: ``noted`` then
``done`` in one write, so a noted row cannot sit past its deadline. A
receipted relevance discard is the ``noise`` terminal. Anything else (a
deferred, locked or local-only result) proves nothing and writes nothing.

### `record_summary(uid: str, capture_id: str, stages: tuple[str, ...], *, revision: int, source_ref: Any, owner_ref: Any, firestore_client: Any = None) -> bool`

One fenced ledger write for the stages :func:`summary_stages` returned.

### `advance(uid: str, capture_id: str, stage: str, *, firestore_client: Any = None, preserve_same_stage_clock: bool = False, **fields: Any) -> bool`

Best-effort ledger write in its own CAS transaction.

``fields`` are the :func:`plan_advance` keyword arguments (``now``,
``reason``, ``end_type``, ``end_at``, ``last_speech_at``, ``quiet_due_at``,
``revision``, ``reopen``, ``speech_seconds``, ``has_speech``,
``speech_basis``, ``home_ready_at``, ``episode_done_at``). ``source_ref``
and ``owner_ref`` fence the write against a deleted source or erased
account. ``then`` names stages that follow ``stage`` in the same write. Returns ``True`` only when a new document was committed. Every
error is swallowed: the real transition already committed and stays
authoritative.

### `iter_window(start: Any, end: Any, *, uid: str, limit: int = DEFAULT_WINDOW_LIMIT, firestore_client: Any = None) -> Iterator[dict[str, Any]]`

Yield one owner's ledger rows with ``admitted_at`` in ``[start, end)``.

Read-only, owner-scoped and bounded. The query is scoped to
``users/{uid}/pipeline_ledger`` so a caller can never read another owner's
rows. Rows are projected to :data:`CENSUS_FIELDS`; raw capture/conversation
ids and the transition history never leave the store. The whole window is
materialized before the first yield, so a truncated window raises
:class:`LedgerWindowTruncated` without handing the caller a prefix. C2 must
read through this helper, never the private store.

The fleet-global aggregate is the one documented exception and reads through
:func:`iter_global_window`; it is not a per-owner read.

### `iter_global_window(start: Any, end: Any, *, limit: int = DEFAULT_WINDOW_LIMIT, firestore_client: Any = None) -> Iterator[tuple[str | None, dict[str, Any]]]`

Yield ``(owner_uid, row)`` across owners with ``admitted_at`` in ``[start, end)``.

The documented fleet-global exception to :func:`iter_window`'s owner scope:
the C2 census aggregates every owner. Same projection, bound and
fail-closed truncation. The uid is returned only to join the conversation
row; it is never part of a census response.

### `retention_start(*, firestore_client: Any = None) -> float | None`

The ledger's global earliest ``admitted_at``, or ``None`` when it is empty.

One bounded read on the retained collection-group index. The window's own
minimum is always ``>= start``, so only this value can prove full lookback.

### `census_window(start: Any, end: Any, *, uid: str, limit: int = DEFAULT_WINDOW_LIMIT, firestore_client: Any = None) -> list[dict[str, Any]]`

Materialized :func:`iter_window`; raises on truncation.

## Internal functions

### `_metric(name: str, kind: Any, doc: str, labels: tuple[str, ...] = ()) -> Any`

### `_epoch(value: Any) -> float | None`

### `_pick(value: Any, existing: Mapping[str, Any] | None, key: str, default: Any = None) -> Any`

### `_bounded_end_type(value: Any) -> str`

### `_bounded_speech_basis(value: Any) -> str`

### `_bounded_speech_seconds(value: Any) -> float | None`

### `_observe_write(outcome: str) -> None`

### `_observe_failure(error: BaseException) -> None`

### `_commit(client: Any, ref: Any, uid: str, stage: str, *, source_ref: Any = None, owner_ref: Any = None, then: tuple[str, ...] = (), preserve_same_stage_clock: bool = False, **kwargs: Any) -> str`
