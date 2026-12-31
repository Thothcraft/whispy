# `database.batch_pipeline_conversation_purge`

<small>`database/batch_pipeline_conversation_purge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_conversation_purge.py)</small>

Resumable, bounded erasure of one tombstoned conversation's batch-pipeline rows.

``purge_batch_owner`` is one uninterrupted pass: it links artifacts and intakes
to the conversation through segment ids it holds in memory, after it has
already erased the jobs/results that carry that link. Interrupt it (a legal
hold, a deadline, a crash) between the two and a rerun can no longer find
those dependents. This pass keeps every dependent reachable:

1. ``discover``  read-only: every matching job/result segment id is persisted
   (content-free) through the run's progress before anything is erased;
2. ``dependents`` artifacts, projections, intakes and shadow jobs that match
   the conversation or a persisted segment are erased;
3. ``parked``    owner-id fallback artifacts, matched the same way;
4. ``segments``  each persisted segment's job/result, the conversation binding,
   is erased last and its record removed only after;
5. ``shadow``    the retained jobstore copy purge, independently of writer mode.

Every destructive step runs in a short unit (``UNIT_MAX_ROWS`` rows or
``UNIT_BUDGET_SECONDS``) inside ``progress.unit()``, which owns the account
gate and re-validates run ownership. The scan position is checkpointed after
each page, so a run can hand off before its task deadline and resume past a
long unmatched prefix.

**`PHASES`** = `('discover', 'dependents', 'parked', 'segments', 'shadow')`

**`DISCOVER_TABLES`** = `('jobs', 'results')`

**`DEPENDENT_TABLES`** = `('artifacts', 'projections', 'intakes', 'shadow_jobs', 'coalesce_groups', 'coalesce_sources', 'coalesce_heads')`

**`UNIT_MAX_ROWS`** = `10`

**`UNIT_BUDGET_SECONDS`** = `1.5`

**`SEGMENT_PAGE`** = `20`

**`OBJECT_DELETE_TIMEOUT_SECONDS`** = `5.0`


## class `PurgeIntentMissing(RuntimeError)`

Deletion intent vanished before traversal; no destructive work is authorized.

## class `ArtifactUploadPending(Exception)`

The current page still owns an upload erasure receipt.

## class `PurgeCheckpointed(Exception)`

The run budget ran out at a checkpoint; the next run resumes from it.

## class `MemberProgress(Protocol)`

- **`position`** = `dict[str, Any]`

### `checkpoint(self, position: dict[str, Any], *, add_segments: tuple[str, Iterable[str]] | None = None) -> None`

Persist position (and newly found segments) under run ownership.

## class `Progress(MemberProgress, Protocol)`

### `segments(self, namespace: str) -> set[str]`

Every persisted segment id for ``namespace``.

### `pending_segments(self, namespace: str, limit: int) -> list[str]`

Persisted segment ids not yet erased.

### `segments_done(self, namespace: str, segment_ids: Iterable[str]) -> None`

Remove erased segment records under run ownership.

### `unit(self) -> ContextManager[Any]`

One destructive unit: account gate + ownership check; yields its ``UnitAuthority``.

### `settle_stuck(self, resolve: Callable[[str], bool]) -> None`

Settle a gate left held by an unknown remote outcome before taking a new one.

### `expired(self) -> bool`

Whether this run must hand off at the next checkpoint.

## Functions

### `purge_conversation(uid: str, conversation_id: str, progress: Progress, *, firestore_client: Any = None, delete_uri: Callable[[str, str], None] | None = None, clock: Callable[[], float] = time.monotonic) -> int`

Erase one conversation using the same traversal as a sealed owner group.

### `purge_conversations(uid: str, members: Mapping[str, MemberProgress], progress: Progress, *, firestore_client: Any = None, delete_uri: Callable[[str, str], None] | None = None, clock: Callable[[], float] = time.monotonic, check_tombstones: bool = True) -> int`

One owner traversal for sealed, independently authorized members.

Each member keeps its own durable segment journal. Associations are saved
before the shared cursor, and every dependent/parked page finishes for the
entire group before any binding is removed. The single-member path retains
its atomic association+cursor checkpoint. A coalesced caller may skip the
precheck only after transactionally checking every member tombstone.

## Internal functions

### `_cursor(client: Any, namespace: str, table: str, after: str | None) -> Any`

### `_ensure_budget(progress: Progress) -> None`

No unit or read batch starts past the run budget; resume replays from the last checkpoint.

### `_in_transaction(client: Any, body: Callable[[Any], Any]) -> Any`

### `_fenced_delete(client: Any, reference: Any, fence: Callable[[Any], None]) -> None`

### `_in_units(progress: Progress, rows: list[Any], erase: Callable[[Any, Any], None], clock: Callable[[], float], settle: Callable[[], None]) -> int`
