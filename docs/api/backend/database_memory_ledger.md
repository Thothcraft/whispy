# `database.memory_ledger`

<small>`database/memory_ledger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_ledger.py)</small>

**`T`** = `TypeVar('T')`

**`MEMORY_COMMIT_PRIVACY_PURGE_PAGE_SIZE`** = `100`

**`_UTC_MIN`** = `datetime.min.replace(tzinfo=timezone.utc)`


## class `HeadConflict(Exception)`

### `__init__(self, expected_parent: Optional[str], current_head: Optional[str])`

## class `LegacyCommitPrivacyFence(RuntimeError)`

A legacy ledger mutation cannot prove it is safe after deletion.

## Functions

### `mutation(mutation_type: str, **payload: Any) -> Dict[str, Any]`

### `add_fact(fact: Dict[str, Any]) -> Dict[str, Any]`

### `normalize_fact_for_ledger(fact: Dict[str, Any]) -> Dict[str, Any]`

### `supersede_fact(fact_id: str, by: Optional[str], kind: str = 'contradict', valid_interval: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

### `refine_fact(fact_id: str, arg_changes: Dict[str, Any]) -> Dict[str, Any]`

### `retract_fact(fact_id: str, reason: str = '') -> Dict[str, Any]`

### `purge_legacy_memory_commits_for_memories(uid: str, memory_ids: List[str], *, firestore_client: Any = None) -> List[str]`

Delete legacy content-bearing commits that reference privacy-deleted IDs.

Canonical apply commits in the shared collection are content-free and have
no ``mutations`` field. Legacy commits embed entire facts, corrections, and
evidence; deleting the document also removes its content-derived ID path.
The legacy head is retired compatibility state and is never repaired into a
second authority after this privacy purge.

### `purge_canonical_privacy_history_for_memories(uid: str, memory_ids: List[str], *, firestore_client: Any = None, preserve_source_replacement_receipts: bool = False, revalidate_gate: bool = False, gate_kind: str = 'explicit_memory_deletion') -> Dict[str, List[str]]`

Remove pre-delete canonical history whose IDs or payload encode content.

The new deletion operation/commit/outbox events are content-free privacy
history and remain. Older operations and their commits/outbox rows are
removed whole because their document IDs digest the plaintext logical
payload; in-place redaction would leave a dictionary oracle in the path.
A mixed legacy commit is removed whole when any mutation references a
deleted identity. This never removes unrelated canonical memory rows.

### `purge_source_replacement_receipts_for_memories(uid: str, memory_ids: List[str], *, firestore_client: Any = None, revalidate_gate: bool = False, gate_kind: str = 'explicit_memory_deletion') -> List[str]`

### `finalize_canonical_privacy_tombstones(uid: str, memory_ids: List[str], *, firestore_client: Any = None, preserve_source_replacement_receipts: bool = False, revalidate_gate: bool = False, gate_kind: str = 'explicit_memory_deletion') -> None`

Remove deterministic IDs after every derived provider is scrubbed.

The caller must first prove vector/search/graph absence. This final step
removes content-derived item/evidence paths and all old history while the
server-keyed V2 anti-resurrection receipt remains for 30 days.

### `add_evidence(fact_id: str, evidence: Dict[str, Any]) -> Dict[str, Any]`

### `remove_evidence(fact_id: str, evidence_id: str) -> Dict[str, Any]`

### `tombstone_evidence(fact_id: str, evidence_id: str, tombstoned_at: Optional[datetime] = None, reason: str = 'source_tombstoned') -> Dict[str, Any]`

### `merge_entities(entity_a: str, entity_b: str, evidence: Optional[Dict[str, Any]] = None, confidence: float = 0.5) -> Dict[str, Any]`

### `split_entity(entity_id: str, into: List[Dict[str, Any]], reason: str = '') -> Dict[str, Any]`

### `reassign_fact_subject(fact_id: str, old: Optional[str], new: Optional[str]) -> Dict[str, Any]`

### `commit_id_for(parent_commit_id: Optional[str], mutations: List[Dict[str, Any]]) -> str`

### `build_commit(parent_commit_id: Optional[str], mutations: List[Dict[str, Any]], *, run_id: Optional[str] = None, commit_time: Optional[datetime] = None) -> Dict[str, Any]`

### `append_commit_to_history(state: Dict[str, Any], commits: Dict[str, Dict[str, Any]], parent_commit_id: Optional[str], mutations: List[Dict[str, Any]], *, run_id: Optional[str] = None, commit_time: Optional[datetime] = None, use_current_head: bool = False) -> Dict[str, Any]`

### `append_commit(uid: str, parent_commit_id: Optional[str], mutations: List[Dict[str, Any]], *, run_id: Optional[str] = None, commit_time: Optional[datetime] = None, projection_writer: Optional[Callable[[Any], None]] = None, use_current_head: bool = False, firestore_client: Any = None) -> Dict[str, Any]`

### `append_commit_with_builder(uid: str, parent_commit_id: Optional[str], mutation_builder: Callable[[Any], Dict[str, Any]], *, run_id: Optional[str] = None, commit_time: Optional[datetime] = None, use_current_head: bool = False, firestore_client: Any = None) -> Dict[str, Any]`

### `read_head(uid: str) -> Optional[str]`

### `fold_commits(commits: List[Dict[str, Any]], valid_time: Optional[datetime] = None) -> Dict[str, Dict[str, Any]]`

### `replay_to(uid: str, commit_time: Optional[datetime] = None, valid_time: Optional[datetime] = None) -> Dict[str, Dict[str, Any]]`

Replay the ledger as of ``commit_time``.

Commits whose ``commit_time`` cannot be coerced are kept, matching
``fold_commits``, which orders them as the earliest commits. A cutoff that
itself cannot be coerced disables cutoff filtering instead of dropping the
whole ledger.

### `diff(commit_a: Dict[str, Any], commit_b: Dict[str, Any]) -> List[Dict[str, Any]]`

### `diff_commits(commits: List[Dict[str, Any]], from_commit_id: Optional[str], to_commit_id: str) -> List[Dict[str, Any]]`

## Internal functions

### `_typed_transactional(func: Callable[..., T]) -> Callable[..., T]`

Create an isolated SDK transaction wrapper for every invocation.

Firestore's ``_Transactional`` wrapper stores mutable retry IDs. Reusing one
module-level instance across request threads can cross-contaminate retries,
so defer constructing it until each call while preserving the typed surface.

### `_typed_doc(doc: Any) -> Dict[str, Any]`

Typed adapter for Firestore DocumentSnapshot.to_dict() (SDK stub gap).

### `_document(database: Any, path: str) -> Any`

### `_mutation_memory_ids(mutations: List[Dict[str, Any]]) -> set[str]`

### `_legacy_commit_fences_need_exact_reads(*, transaction: Any, database: Any, collections: MemoryCollections) -> bool`

Cheap transactional probes that pre-screen the per-memory privacy fences.

The fences below only fire on a tombstoned override, a tombstoned item, or
an unreadable document. Most users have no ``memory_historical_overrides``
document and no tombstoned item at all, so two limit-1 existence queries
replace the two phantom per-memory lookups that dominated Firestore
NOT_FOUND read volume (cost card C015): an empty query bills a single read
instead of one NOT_FOUND lookup per mutation id.

Returns True — run the exact per-memory reads — when either probe matches,
so every fence outcome is unchanged for users with suppression history.
A probe this backend cannot run (test fakes, partial SDK surfaces)
conservatively returns True.

### `_assert_legacy_commit_privacy_fences(*, transaction: Any, database: Any, uid: str, mutations: List[Dict[str, Any]]) -> None`

Serialize legacy commits with deletion and reject retired identities.

### `_state_head_write_payload(*, transaction: Any, user_ref: Any, uid: str, state: Dict[str, Any], commit: Dict[str, Any]) -> Dict[str, Any]`

Keep canonical trusted fields when the legacy ledger advances its own head.

The legacy ledger's ``current_head_commit_id`` is independent from the
canonical apply stream's ``head_commit_id``.  Older ledger writes replaced
the shared document and erased the canonical fields.  If an old write has
already clobbered them, repair only from the transactional canonical control
record; do not fabricate a trusted generation.

### `_value_references_memory_id(value: Any, target_ids: set[str]) -> bool`

### `_iter_collection_documents(collection: Any) -> Any`

### `_finalize_canonical_privacy_tombstones_transaction(transaction: Any, database: Any, collections: MemoryCollections, target_ids: List[str], *, revalidate_gate: bool = False, gate_kind: str = 'explicit_memory_deletion') -> None`

`@_typed_transactional`

Atomically remove one already-bounded tombstoned lineage.

Tombstone creation is transaction-bounded below Firestore's mutation cap,
so the corresponding item/evidence/assertion removal also fits.  Keeping
this final physical step atomic is the retry inventory: a failed commit
leaves every content-free tombstone in place so any lineage member can
reconstruct the complete cleanup set on the next request.

### `_json_default(value: Any) -> Any`

### `_canonical_json(value: Any) -> str`

### `_append_commit_transaction(transaction: Any, database: Any, uid: str, parent_commit_id: Optional[str], mutations: List[Dict[str, Any]], run_id: Optional[str], commit_time: Optional[datetime], projection_writer: Optional[Callable[[Any], None]], use_current_head: bool) -> Dict[str, Any]`

`@_typed_transactional`

### `_append_commit_with_builder_transaction(transaction: Any, database: Any, uid: str, parent_commit_id: Optional[str], mutation_builder: Callable[[Any], Dict[str, Any]], run_id: Optional[str], commit_time: Optional[datetime], use_current_head: bool) -> Dict[str, Any]`

`@_typed_transactional`

### `_coerce_utc_datetime(value: Any) -> Optional[datetime]`

### `_commit_sort_key(commit: Dict[str, Any]) -> datetime`

### `_resolve_arg_change(value: Any) -> Any`

### `_apply_mutation(facts: Dict[str, Dict[str, Any]], item: Dict[str, Any], commit_time: Optional[datetime]) -> None`

### `_apply_arg_changes(fact: Dict[str, Any], arg_changes: Dict[str, Any]) -> None`

### `_fact_valid_at(fact: Dict[str, Any], valid_time: datetime) -> bool`
