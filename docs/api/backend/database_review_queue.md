# `database.review_queue`

<small>`database/review_queue.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/review_queue.py)</small>

**`REVIEW_PURGE_ARRAY_CONTAINS_ANY_CHUNK_SIZE`** = `30`

**`REVIEW_PURGE_PAGE_SIZE`** = `100`

**`REVIEW_LIST_PAGE_SIZE`** = `100`

**`REVIEW_LIST_STALE_PAGE_ALLOWANCE`** = `2`

**`REVIEW_LIST_MAX_LIMIT`** = `500`

**`REVIEW_LIST_LEGACY_SCAN_LIMIT`** = `100`

**`REVIEW_LIST_LEGACY_CURSOR_SCHEMA_VERSION`** = `'memory_review_legacy_scan_cursor.v1'`

**`REVIEW_LIST_LEGACY_CREATED_AT_SENTINEL`** = `datetime.min.replace(tzinfo=timezone.utc)`

**`REVIEW_EXPIRE_PAGE_SIZE`** = `100`

**`REVIEW_EXPIRE_REASON`** = `'review_queue_expired_by_owner'`

**`_UNREAD_SOURCE_SNAPSHOT`** = `object()`


## Functions

### `permitted_uses(status: str) -> Set[str]`

### `can_use_for_action(status: str, action_kind: str) -> bool`

### `impact_score(new_fact: Dict[str, Any], conflict_fact: Dict[str, Any]) -> float`

### `should_escalate_conflict(new_fact: Dict[str, Any], conflict_fact: Dict[str, Any]) -> bool`

### `create_review_conflict(uid: str, *, fact: Dict[str, Any], conflict_with: List[str], source_commit_id: Optional[str] = None, source_short_term_id: Optional[str] = None, impact: Optional[float] = None, ttl_hours: int = 72, db_client: Any = None) -> Dict[str, Any]`

### `expire_review_conflicts(uid: str, *, created_before: datetime, dry_run: bool = True, firestore_client: Any = None) -> Dict[str, Dict[str, int]]`

Retire old pending reviews without invoking any memory resolution authority.

Counts cover eligible rows only, grouped by resulting status and authority.
Scan document IDs so sparse historical rows need no new composite index.
A concurrent update fails the precondition instead of overwriting a decision;
rerunning is safe, including after a partially completed pass.

### `purge_stale_review_conflicts_for_memories(uid: str, memory_ids: List[str], *, reason: str = 'source_memory_deleted', db_client: Any = None, include_legacy_commits: bool = False, preserve_source_replacement_receipts: bool = False, revalidate_gate: bool = False, gate_kind: str = 'explicit_memory_deletion') -> List[str]`

Purge every review-derived record that references removed memories.

### `list_review_conflicts(uid: str, status: str = 'pending', limit: int = 100) -> List[Dict[str, Any]]`

### `get_review_conflict(uid: str, review_id: str) -> Optional[Dict[str, Any]]`

### `timeout_decision(item: Dict[str, Any], current_veracity: float) -> str`

### `accepted_fact(candidate: Dict[str, Any]) -> Dict[str, Any]`

### `resolution_mutations(item: Dict[str, Any], decision: str, correction: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]`

### `record_correction(uid: str, *, item: Dict[str, Any], decision: str, prior_head_diff: List[Dict[str, Any]], final_correction: Optional[Dict[str, Any]] = None, reason: str = '') -> Dict[str, Any]`

### `resolve_review_conflict(uid: str, review_id: str, decision: str, *, correction: Optional[Dict[str, Any]] = None, reason: str = '', current_veracity: Optional[float] = None) -> Dict[str, Any]`

### `append_resolution_commit(uid: str, item: Dict[str, Any], decision: str, correction: Optional[Dict[str, Any]], mutations: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]`

### `resolve_expired_review_conflicts(uid: str, *, now: Optional[datetime] = None, current_veracity_by_fact: Optional[Dict[str, float]] = None, limit: int = 100) -> List[Dict[str, Any]]`

## Internal functions

### `_contains_deleted_memory_identity(value: Any, target_ids: Set[str]) -> bool`

Find exact legacy memory identities in arbitrarily shaped correction audit data.

### `_purge_correction_history_for_memories(uid: str, memory_ids: List[str], *, reason: str, db_client: Any, revalidate_gate: bool = False, gate_kind: str = 'explicit_memory_deletion') -> List[str]`

Exhaustively scrub legacy and current correction rows for deleted IDs.

Older rows predate ``fact_id``/``referenced_memory_ids`` fields and can hold
content in nested mutation structures.  A bounded page scan is therefore
required for privacy completeness; it is deliberately not a silent indexed
prefix lookup.

### `_review_referenced_memory_ids(item: Dict[str, Any]) -> Set[str]`

### `_review_conflict_sort_key(item: Dict[str, Any]) -> tuple[float, datetime]`

### `_authoritative_canonical_review_projection(uid: str, item: Dict[str, Any], *, source_snapshot: Any = _UNREAD_SOURCE_SNAPSHOT) -> Dict[str, Any]`

Fail closed when a derived canonical review no longer owns its source item.

### `_authoritative_canonical_review_page(uid: str, items: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

Batch canonical source reads so each bounded queue page costs one source round trip.

### `_stale_review_self_heal_update(item: Dict[str, Any], projected: Dict[str, Any], *, now: datetime) -> Optional[Dict[str, Any]]`

Build the idempotent redaction that removes one stale row from pending scans.

### `_repair_scanned_review_documents(documents: List[Any], original_items: List[Dict[str, Any]], projected_items: List[Dict[str, Any]], *, backfill_rank_fields: bool = False) -> None`

Redact stale rows and drain sparse rows into the normal ranked query.

### `_legacy_scan_cursor_ref(uid: str, status: str) -> Any`

### `_read_legacy_scan_cursor(uid: str, status: str) -> Optional[str]`

### `_advance_legacy_scan_cursor(uid: str, status: str, *, prior_cursor_id: Optional[str], documents: List[Any]) -> None`

### `_is_canonical_review_item(item: Dict[str, Any]) -> bool`

### `_append_canonical_resolution_commit(uid: str, item: Dict[str, Any], decision: str, correction: Optional[Dict[str, Any]], reason: str) -> Optional[Dict[str, Any]]`

Resolve a canonical review through its sole mutation authority.

### `_build_correction_record(uid: str, *, item: Dict[str, Any], decision: str, prior_head_diff: List[Dict[str, Any]], final_correction: Optional[Dict[str, Any]] = None, reason: str = '', now: Optional[datetime] = None) -> Dict[str, Any]`

### `_persist_non_active_review_resolution(uid: str, item: Dict[str, Any], decision: str, reason: str, commit_result: Optional[Dict[str, Any]]) -> None`

### `_delete_review_conflicts_idempotently(memory_service: Any, uid: str, memory_ids: List[str]) -> None`

Tombstone review conflicts as one bounded canonical operation.

The legacy review ledger is written after canonical mutations for wire
compatibility.  A retry can therefore observe conflicts already
tombstoned if the ledger write failed; filter those identities before the
batch operation and treat a fully tombstoned 404 as success.  Active or
unknown identities still fail closed instead of silently dropping a
conflict.
