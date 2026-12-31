# `database.goals`

<small>`database/goals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/goals.py)</small>

Canonical goal persistence with explicit focus and relationship lifecycle.

**`DEFAULT_FOCUS_CAP`** = `5`

**`TASK_INTELLIGENCE_CONTROL_COLLECTION`** = `'task_intelligence_control'`

**`TASK_INTELLIGENCE_CONTROL_DOCUMENT`** = `'state'`

**`MUTATION_RECEIPTS_COLLECTION`** = `'workflow_mutation_receipts'`


## class `FirestoreGoals`

### `__init__(self, space_id: str, *, firestore_client: Any = None, transaction: Any = None)`

### `create_document(self, goal_data: Dict[str, Any], max_goals: int = DEFAULT_FOCUS_CAP, *, firestore_client: Any = None) -> Dict[str, Any]`

### `create_idempotent_document(self, goal_data: Dict[str, Any], *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> Dict[str, Any]`

### `update_document(self, goal_id: str, updates: Dict[str, Any], *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

### `focus_document(self, goal_id: str, *, idempotency_key: str, account_generation: int, replacement_goal_id: Optional[str] = None, focus_rank: Optional[int] = None, focus_cap: int = DEFAULT_FOCUS_CAP, firestore_client: Any = None) -> Dict[str, Any]`

### `unfocus_document(self, goal_id: str, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> Dict[str, Any]`

### `transition_lifecycle_document(self, goal_id: str, *, status: GoalStatus, relationship_disposition: GoalRelationshipDisposition, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> Dict[str, Any]`

### `append_progress_document(self, goal_id: str, event: GoalProgressEventCreate, *, idempotency_key: Optional[str], account_generation: Optional[int], authority_account_generation: Optional[int] = None, authority_source_generation: Optional[int] = None, first_write_wins: bool = False, firestore_client: Any = None) -> GoalProgressEvent`

### `update_progress_document(self, goal_id: str, current_value: float, *, idempotency_key: Optional[str] = None, account_generation: Optional[int] = None, authority_account_generation: Optional[int] = None, authority_source_generation: Optional[int] = None, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

### `delete_document(self, goal_id: str, *, firestore_client: Any = None) -> bool`

### `get(self, goal_id: str) -> GoalEntity | None`

### `create(self, draft: GoalCreate, *, mutation_id: str | None = None) -> GoalEntity`

### `create_idempotent(self, draft: GoalCreate, *, idempotency_key: str, account_generation: int) -> GoalEntity`

### `get_user_goal(self) -> GoalEntity | None`

### `get_user_goals(self, limit: int = 3) -> list[GoalEntity]`

### `get_all(self, *, include_inactive: bool = False, limit: int | None = None) -> list[GoalEntity]`

### `update(self, goal_id: str, patch: GoalUpdate, *, expected_revision: int | None = None, mutation_id: str | None = None) -> GoalEntity | None`

### `focus(self, goal_id: str, *, idempotency_key: str, account_generation: int, replacement_goal_id: str | None = None, focus_rank: int | None = None, focus_cap: int = 5) -> GoalEntity`

### `unfocus(self, goal_id: str, *, idempotency_key: str, account_generation: int) -> GoalEntity`

### `transition_lifecycle(self, goal_id: str, *, status: str, relationship_disposition: str, idempotency_key: str, account_generation: int) -> GoalEntity`

### `append_progress_event(self, goal_id: str, event: dict[str, Any], *, idempotency_key: str, account_generation: int) -> GoalProgressEventEntity`

### `list_progress_events(self, goal_id: str, *, limit: int = 100) -> list[GoalProgressEventEntity]`

### `update_progress(self, goal_id: str, current_value: float, *, idempotency_key: str | None = None, account_generation: int | None = None) -> GoalEntity | None`

### `get_history(self, goal_id: str, *, days: int = 30) -> list[dict[str, Any]]`

### `delete(self, goal_id: str) -> bool`

### `read_control(self) -> dict[str, Any]`

### `write_control(self, patch: dict[str, Any]) -> None`

### `begin_mutation(self, *, operation: str, idempotency_key: str, account_generation: int, request: dict[str, Any]) -> dict[str, Any] | None`

### `finish_mutation(self, *, operation: str, idempotency_key: str, account_generation: int, request: dict[str, Any], result: dict[str, Any]) -> None`

### `purge(self, space_id: str) -> int`

**Internal methods**

### `_read(self, ref)`

### `_post_commit(self, callback)`

### `_transaction_write(self, transaction, operation, ref, *args, **kwargs)`

### `_document_write(self, ref, operation, *args, **kwargs)`

### `_apply_transaction(self, fn, transaction, *, task_writes = False)`

### `_touch(self)`

### `_fence(self)`

### `_entity(self, data: dict[str, Any]) -> GoalEntity`

`@overload`

### `_entity(self, data: None) -> None`

`@overload`

### `_entity(self, data: dict[str, Any] | None) -> GoalEntity | None`

### `_task_write(self, transaction, operation, ref, payload)`

## Functions

### `goal_document_ref(uid: str, goal_id: str, *, firestore_client: Any = None)`

Shared transaction seam for workflow relationship validation.

### `validate_first_open_authority(write_transaction: Any, *, uid: str, account_generation: int, source_generation: int, firestore_client: Any) -> None`

Fence internal goal mutation against deletion and account recreation.

### `ensure_released_goal_aliases(goal: dict[str, Any]) -> dict[str, Any]`

Fill non-null released-client aliases for API responses without rewriting storage.

Qualitative goals still expose inert numeric placeholders so older clients that
require non-null ``goal_type`` / bounds keep decoding. New clients should prefer
``metric is None`` plus canonical text fields.

### `normalize_goal_storage(data: dict[str, Any], *, goal_id: Optional[str] = None) -> dict[str, Any]`

Project legacy rows into the canonical goal shape without changing authority.

### `get_goal_by_id(uid: str, goal_id: str, *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

### `get_user_goal(uid: str, *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

Released compatibility projection: focused first, otherwise oldest non-terminal goal.

### `get_user_goals(uid: str, limit: int = 3, *, firestore_client: Any = None) -> List[Dict[str, Any]]`

### `get_all_goals(uid: str, include_inactive: bool = False, *, limit: Optional[int] = None, firestore_client: Any = None) -> List[Dict[str, Any]]`

Fetch a user's goals, newest first.

``limit`` bounds the returned page after the in-Python newest-first sort. It is opt-in:
every existing caller omits it and keeps the full-list behaviour they rely on.

The bound is deliberately NOT pushed into the Firestore query: ``order_by('created_at')``
excludes documents that lack the field entirely, and legacy or manually created goals can
lack ``created_at`` — a query-level order+limit would silently drop them. Instead the full
stream is sorted here (goals without ``created_at`` coerce to ``datetime.min`` and sort
last) and the page is sliced, so the bound caps the response payload while dateless legacy
goals still appear once dated goals run out.

### `create_goal(uid: str, goal_data: Dict[str, Any], max_goals: int = DEFAULT_FOCUS_CAP, *, firestore_client: Any = None) -> Dict[str, Any]`

Create a goal without implicitly changing any other goal's lifecycle.

### `create_goal_idempotent(uid: str, goal_data: Dict[str, Any], *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> Dict[str, Any]`

Create one canonical goal for a generation-scoped UI occurrence.

### `update_goal(uid: str, goal_id: str, updates: Dict[str, Any], *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

### `focus_goal(uid: str, goal_id: str, *, idempotency_key: str, account_generation: int, replacement_goal_id: Optional[str] = None, focus_rank: Optional[int] = None, focus_cap: int = DEFAULT_FOCUS_CAP, firestore_client: Any = None) -> Dict[str, Any]`

### `unfocus_goal(uid: str, goal_id: str, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> Dict[str, Any]`

### `transition_goal_lifecycle(uid: str, goal_id: str, *, status: GoalStatus, relationship_disposition: GoalRelationshipDisposition, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> Dict[str, Any]`

### `append_goal_progress_event(uid: str, goal_id: str, event: GoalProgressEventCreate, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> GoalProgressEvent`

### `list_goal_progress_events(uid: str, goal_id: str, *, limit: int = 100, firestore_client: Any = None) -> list[GoalProgressEvent]`

### `update_goal_progress(uid: str, goal_id: str, current_value: float, *, idempotency_key: Optional[str] = None, account_generation: Optional[int] = None, authority_account_generation: Optional[int] = None, authority_source_generation: Optional[int] = None, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

### `get_task_workflow_account_generation(uid: str, *, firestore_client: Any = None) -> int`

Read the generation fence needed by internal idempotent goal events.

### `get_goal_history(uid: str, goal_id: str, days: int = 30, *, firestore_client: Any = None) -> List[Dict[str, Any]]`

### `delete_goal(uid: str, goal_id: str, *, firestore_client: Any = None) -> bool`

Released DELETE compatibility: soft-abandon and retain relationships.

## Internal functions

### `_history_date_str(uid: str, now: datetime, *, firestore_client: Any = None) -> str`

The goal-history document id: the user's own calendar day, not UTC's.

``goal_history`` is keyed one document per day (``write_transaction.set``/
``.set(merge=True)`` on ``document(<date>)``), so bucketing by UTC date splits
or merges a user's day at the wrong boundary for anyone not on UTC — the same
class of bug already fixed for the proactive-notification cap, which resolves
the zone via ``database.notifications.resolve_user_timezone``.

Reads ``time_zone`` directly through ``_get_db(firestore_client)`` (the same
seam every other read in this module goes through) rather than calling into
``database.notifications``: that function has no ``firestore_client`` seam of
its own, so it always hit the real client — invisible in this module's own
tests, which inject a fake client, but it broke a *different* module's tests
that exercise ``goals.py`` through ``firestore_client=fake_db`` and don't know
to fake out `database.notifications` too. Any failure (missing field, bad
zone, a transient read error) falls back to UTC rather than raising, matching
the fail-soft posture the rest of this codebase uses for non-critical reads.

### `_get_db(firestore_client: Any = None) -> Any`

### `_goal_ref(uid: str, goal_id: str, *, firestore_client: Any = None)`

### `_goal_control_ref(uid: str, *, firestore_client: Any)`

### `_validate_write_control(snapshot: Any, *, uid: str, account_generation: int) -> None`

Validate only the persisted generation fence for a task mutation.

### `_goal_mutation_receipt_ref(uid: str, *, operation: str, idempotency_key: str, account_generation: int, firestore_client: Any)`

### `_begin_goal_mutation(write_transaction: Any, *, uid: str, operation: str, idempotency_key: str, account_generation: int, request_payload: dict[str, Any], firestore_client: Any) -> tuple[Any, Optional[dict[str, Any]], str]`

### `_finish_goal_mutation(write_transaction: Any, receipt_ref: Any, *, request_hash: str, result: dict[str, Any], now: datetime) -> None`

### `_goal_dict(doc: Any) -> Dict[str, Any]`

### `_snapshot_dict(doc: Any) -> Dict[str, Any]`

### `_coerce_created_at(value: Any) -> datetime`

### `_goal_created_at_sort_key(goal: Dict[str, Any]) -> datetime`

### `_safe_float(value: Any, default: float) -> float`

### `_safe_int(value: Any, default: int) -> int`

### `_metric_from_storage(data: dict[str, Any]) -> Optional[GoalMetric]`

### `_metric_aliases(metric: Optional[GoalMetric]) -> dict[str, Any]`

Released numeric aliases for metric-backed goals only.

Qualitative goals omit tracker aliases so clients rely on ``metric=null``
and canonical text fields instead of a fake 0-10 scale projection.

### `_normalize_goal_documents(documents: Any) -> List[Dict[str, Any]]`

Normalize streamed goal snapshots independently so one corrupt row cannot hide peers.

Snapshot conversion and stream iteration stay outside the per-row error boundary. A Firestore
read failure therefore still propagates to callers; only invalid stored goal payloads are
skipped, with a diagnostic that contains no row contents.

### `_new_goal_payload(goal_data: Dict[str, Any], *, goal_id: str, now: datetime, account_generation: int = 0) -> dict[str, Any]`

### `_metric_validation_message(exc: ValidationError) -> str`

Client-facing detail for a metric contradiction raised at the merge.

### `_append_goal_progress_event(uid: str, goal_id: str, event: GoalProgressEventCreate, *, idempotency_key: Optional[str], account_generation: Optional[int], authority_account_generation: Optional[int] = None, authority_source_generation: Optional[int] = None, first_write_wins: bool = False, firestore_client: Any = None) -> GoalProgressEvent`
