# `utils.memory.canonical_memory_adapter`

<small>`utils/memory/canonical_memory_adapter.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/canonical_memory_adapter.py)</small>

Thin adapter over canonical apply/read services for the universal MemoryService.

**`_ALLOWED_MEMORY_VISIBILITIES`** = `{'private', 'public', 'shared'}`

**`_LEDGER_WRITE_AUTHORITY`** = `object()`

**`_DIRECT_USER_LEDGER_WRITE_AUTHORITY`** = `object()`

**`_DIRECT_USER_LEDGER_EVIDENCE_TYPES`** = `{'explicit_user_statement', 'explicit_user_correction', 'explicit_user_reopen', 'explicit_user_revert'}`

**`_LEDGER_SCHEMA_VERSION`** = `'knowledge_ledger.v1'`

**`_RETRACT_CONFLICT_ATTEMPTS`** = `5`

**`_RETRACT_CONFLICT_BACKOFF_SECONDS`** = `(0.05, 0.1, 0.25, 0.5)`

**`_REPLACEMENT_CONFLICT_BACKOFF_SECONDS`** = `(0.05, 0.1, 0.25, 0.5)`

**`_IMMEDIATE_REPLACEMENT_RETRY_BACKOFF`** = `(0.0, 0.0)`

**`_SETTLED_PROMOTION_FIELDS`** = `frozenset({'route', 'reconciliation', 'target_memory_id', 'relationship_to_user', 'aboutness', 'basis_for_memory', 'conf`

**`_CANONICAL_SCAN_PAGE_MAX`** = `500`

**`_CANONICAL_SCAN_LINEAGE_MAX_HOPS`** = `12`

**`_LEDGER_SEARCH_MAX_PROVIDER_CANDIDATES`** = `60`

**`_SUBJECT_SCOPE_ALIASES`** = `{'media_screen': MemorySubjectScope.third_party.value}`

**`_SUBJECT_SCOPE_VALUES`** = `{scope.value for scope in MemorySubjectScope}`

**`_ATTRIBUTION_OVERRIDE_KEYS`** = `('source', 'question_version', 'model', 'p_user', 'threshold', 'pipeline_subject_attribution', 'pipeline_subject_entity_`

**`_DUPLICATE_ADD_ROW_REASON`** = `'add patch new_memory_id already exists'`

**`_EXTERNAL_EVIDENCE_REISSUE_LIMIT`** = `25`

**`_EXTERNAL_MEMORY_ID_REISSUE_LIMIT`** = `25`

**`_EXTERNAL_WRITE_CONFLICT_ATTEMPTS`** = `3`

**`_EXTERNAL_EVIDENCE_SOURCE_IDENTITY_FIELDS`** = `set(EVIDENCE_IDENTITY_FIELDS) - {'evidence_id'}`


## class `CanonicalBatchMutationLimitError(ValueError)`

Raised before commit when a canonical batch cannot fit one transaction.

## class `CanonicalMemoryNotFoundError(ValueError)`

Raised when an item is absent or already tombstoned during an atomic batch read.

## class `ConversationReplacementConflictError(RuntimeError)`

Conversation source replacement exhausted its bounded conflict retries.
Subclasses :class:`RuntimeError` so pre-existing callers keep their
``except RuntimeError`` contract. Callers that can retry the operation —
cascade delete, merge — get a typed signal instead of an opaque 500
(#11726).

## class `BoundedLedgerSearchHydration`

Named result for bounded provider-candidate and lineage hydration.

Decorators: `dataclass(frozen=True)`

- **`candidate_items`** = `Tuple[MemoryItem, ...]`
- **`lineage_items_by_id`** = `Dict[str, MemoryItem]`
- **`survivor_items_by_id`** = `Dict[str, MemoryItem]`

## class `_VectorBudgetOptions(TypedDict)` *(internal)*

- **`timeout_seconds`** = `float`
- **`owner_summary`** = `bool`

## class `_DeferredCanonicalPrivacyFinalization` *(internal)*

Decorators: `dataclass`

- **`uid`** = `str`
- **`db_client`** = `Any`
- **`memory_ids`** = `List[str]`

## Functions

### `mint_direct_user_write_authority() -> object`

Mint the in-process capability held by authenticated user routes.
The returned object carries no user data and is intentionally checked by
identity.  Internal integration and extraction callers cannot opt into
the direct-user ledger seam by setting a payload field.

### `is_direct_user_write_authority(value: object | None) -> bool`

Return whether ``value`` is the route-minted direct-user capability.

### `invalidate_kg_for_memory_retraction(uid: str, memory_ids: List[str], *, db_client: Any = None) -> None`

Prune retracted/superseded memory citations from the user's KG.

### `extraction_memory_id(*, uid: str, source_id: str, content: str, subject_entity_id: Optional[str] = None) -> str`

Hash-derived neutral memory id, partitioned by non-default subject.

### `search_result_to_memorydb(uid: str, item: Dict[str, Any], *, owner_summary: bool = False) -> MemoryDB`

### `memory_item_to_memorydb(item: MemoryItem) -> MemoryDB`

Map the released chat view; owner-summary search preserves attribution separately.

Owner ruling 2026-11-15 permits all account-owned background, without changing
this compatibility view or canonical self-profile slot admission.

### `read_canonical_memories(uid: str, *, limit: int = 100, offset: int = 0, db_client: Any = None, device_scope_request: Optional[DeviceScopeRequest] = None, include_pending_processing: bool = False, include_archive: bool = False, now: Optional[datetime] = None, budget: Optional[ListReadBudget] = None, as_of: Optional[datetime] = None) -> List[MemoryDB]`

Read canonical items, optionally exposing explicit pending submissions.

Pending text is withheld by default so agent/chat consumers cannot use raw
submissions. Dedicated memory-list APIs opt in and display those records as
Short-term while processing is underway.

Archive rows stay excluded unless ``include_archive`` is an explicit owner
opt-in. That flag is the only way this default list gains
``archive_capability``; chat/MCP archive routes keep their own grants.
With a ``budget`` the authoritative item stream runs under the request's
per-RPC timeout and charges every fetched row (#11831).

### `read_canonical_scan_page(uid: str, *, limit: int = 100, start_after: Optional[CanonicalScanCursor] = None, db_client: Any = None, device_scope_request: Optional[DeviceScopeRequest] = None, include_pending_processing: bool = False, include_archive: bool = False, now: Optional[datetime] = None, budget: Optional[ListReadBudget] = None, as_of: Optional[datetime] = None, item_filter: Optional[Callable[[MemoryItem], bool]] = None, candidate_snapshots: Optional[List[Any]] = None) -> Tuple[List[CanonicalScanSlot], bool]`

Read a bounded canonical keyset, or apply its policy to supplied candidates.

Normal order is ``updated_at DESC, __name__ ASC``. Ineligible rows yield
None slots so callers advance the scan; payload/document ID mismatches fail
closed. Supplied candidate snapshots retain all access/device/archive/lineage
checks. Callers refill filtered pages; the canonical set is never reloaded.

### `search_canonical_memories(uid: str, query: str, *, limit: int = 5, db_client: Any = None, vector_query: Any = None, device_scope_request: Optional[DeviceScopeRequest] = None, item_filter: Optional[Callable[[MemoryItem], bool]] = None, ledger_kinds: Optional[Collection[str]] = None, view: str = 'released', as_of: Optional[datetime] = None, vector_only: bool = False, budget: Optional[ListReadBudget] = None, owner_summary: bool = False) -> List[Dict[str, Any]]`

Hybrid search over default-visible Short-term and Long-term memories.

### `read_canonical_memory_item(uid: str, memory_id: str, *, db_client: Any = None, include_inactive: bool = False) -> Optional[MemoryItem]`

Read an active owner item; Review may inspect inactive rows to classify exclusion.

### `write_canonical_extraction_memory(uid: str, data: Dict[str, Any], *, db_client: Any = None, evidence_items: Optional[List[MemoryEvidence]] = None, _ledger_authority: object | None = None, _direct_user_authority: object | None = None, required_source_item: Optional[MemoryItem] = None, ledger_reopen_receipt: Optional[MemoryLedgerReopenReceipt] = None, review_resolution: Optional[CanonicalReviewResolution] = None, admit_neighbors: bool = True) -> str`

`@after_write('memory_items')`

Persist one memory to memory_items + ledger (extraction or external/manual writes).

### `write_canonical_external_memory(uid: str, data: Dict[str, Any], *, db_client: Any = None, review_resolution: Optional[CanonicalReviewResolution] = None) -> str`

Persist a manual/API/integration memory via the canonical apply path.

After writer-mode cutover these creates stay admitted as user writes so
POST /v3/memories and desktop create_memory do not 503 in ledger mode.

### `write_canonical_knowledge_ledger_memory(uid: str, data: Dict[str, Any], *, db_client: Any = None, required_source_item: Optional[MemoryItem] = None, ledger_reopen_receipt: Optional[MemoryLedgerReopenReceipt] = None) -> str`

Dedicated canonical boundary for exactly ``knowledge_ledger.v1`` rows.

### `write_canonical_direct_user_knowledge_ledger_memory(uid: str, data: Dict[str, Any], *, db_client: Any = None, required_source_item: Optional[MemoryItem] = None, ledger_reopen_receipt: Optional[MemoryLedgerReopenReceipt] = None) -> str`

Dedicated boundary for an explicit user fact or correction append.

### `close_canonical_ledger_item(uid: str, memory_id: str, *, valid_to: Optional[datetime] = None, db_client: Any = None) -> MemoryItem`

Close one ledger row while preserving it as searchable history.

### `close_canonical_legacy_generated_history(uid: str, memory_id: str, *, expected_item_revision: int, expected_tier: MemoryLayer, valid_to: Optional[datetime] = None, db_client: Any = None) -> MemoryItem`

Idempotently close one surviving legacy Short-term row as history.

### `replace_conversation_sourced_memories(uid: str, conversation_id: str, items: List[Dict[str, Any]], *, db_client: Any = None, conflict_backoff_seconds: Sequence[float] = _REPLACEMENT_CONFLICT_BACKOFF_SECONDS, empty_set_intent: str = 'retraction', claim_destructive_gate: bool = True) -> Dict[str, Any]`

Atomically replace one conversation's complete canonical memory set.

Every same-account canonical write races the account-global control CAS, so
a conflicted round must re-plan against the control the peer left behind.
``conflict_backoff_seconds`` bounds those rounds: one entry per retry, and
the number of attempts is ``len(...) + 1``.

``empty_set_intent`` states what an empty ``items`` means for this caller
(FC-destructive-gate-keyed-on-proxy-for-intent: emptiness alone cannot
carry intent). ``"retraction"`` — the default, and the only meaning before
this parameter existed — treats it as "remove this conversation's rows",
which demands ``explicit_memory_deletion`` authority whenever rows exist.
``"extraction"`` declares the empty set an extraction outcome: when the
conversation already has rows and no deletion gate is held, the existing
rows are kept and the call resolves as a no-op instead of failing —
extraction variance is not permission to destroy knowledge.

``claim_destructive_gate`` is True for account-scale privacy deletion.
Sync-bridge donor retraction passes False: it still retracts rows, but
fences against a live wipe instead of taking the exclusive account lock.

### `adapt_canonical_memory_to_knowledge_ledger(uid: str, memory_id: str, *, expected_item_revision: int, updates: Dict[str, Any], db_client: Any = None) -> MemoryItem`

Idempotently adapt one active Long-term row in place to ledger metadata.

This is a migration primitive, not a scanner or rollout switch. Callers
must authorize and bound the cohort separately, then write the per-user
completion marker only after every blocking row is adjudicated.

### `update_canonical_memory_content(uid: str, memory_id: str, content: str, *, db_client: Any = None) -> MemoryItem`

### `refine_canonical_memory(uid: str, memory_id: str, arg_changes: Dict[str, Any], *, db_client: Any = None, review_resolution: Optional[CanonicalReviewResolution] = None) -> MemoryItem`

Apply a released review-queue correction through canonical state.

Historical review records can carry structured argument changes in addition
to replacement content. One canonical patch preserves those changes and
returns the item to required Short-term processing; no historical writer is
involved.

### `update_canonical_memory_visibility(uid: str, memory_id: str, visibility: str, *, db_client: Any = None) -> MemoryItem`

### `update_canonical_memory_review(uid: str, memory_id: str, value: bool, *, db_client: Any = None) -> MemoryItem`

### `resolve_canonical_memory_review(uid: str, memory_id: str, *, review_id: str, decision: str, correction: Optional[Dict[str, Any]] = None, reason: str = '', db_client: Any = None) -> Dict[str, Any]`

Resolve a canonical review without creating legacy memory authority.

Accepted and corrected candidates return to pending Short-term so the
canonical consolidation route remains the only Long-term admission owner.
Rejected and dropped candidates are privacy-tombstoned through the same
ledger transaction used by product deletion.

### `update_canonical_memory_product_fields(uid: str, memory_id: str, *, tags: Optional[List[str]] = None, category: Optional[str] = None, is_baseline: Optional[bool] = None, is_read: Optional[bool] = None, is_dismissed: Optional[bool] = None, db_client: Any = None) -> MemoryItem`

### `defer_conversation_privacy_finalization(uid: str, *, db_client: Any) -> Iterator[List[str]]`

`@contextmanager`

Keep retry tombstones until MemoryService purges the complete task set.

Only provider-proven IDs are collected; no history read is cached. Bind
the scope to both the user and client so nested work cannot enlist a
different account or database in this task's finalization. The
caller must run the mandatory final projection purge after this scope and
before removing source-replacement receipts. On failure, both the durable
tombstones and receipts remain available to reconstruct cleanup on retry.

### `purge_canonical_memory_projections(uid: str, memory_ids: List[str], *, db_client: Any, reason: str, include_review_queue: bool = True, revalidate_gate: bool = False, gate_kind: str = 'explicit_memory_deletion', preserve_source_replacement_receipts: bool = False) -> None`

Fail closed until every content-bearing canonical projection is gone.

### `canonical_memory_lineage_ids(uid: str, requested_memory_ids: List[str], *, db_client: Any = None) -> List[str]`

Return the complete canonical lineage, including privacy tombstones.

Explicit-deletion retries use this after the authoritative transaction has
already tombstoned the requested row. Retained canonical alias pointers are
content-free and keep the physical legacy cleanup set reconstructible.

### `retract_conversation_sourced_memories(uid: str, conversation_id: str, *, db_client: Any = None, claim_destructive_gate: bool = True) -> Dict[str, Any]`

### `delete_canonical_memory(uid: str, memory_id: str, *, db_client: Any = None) -> List[str]`

### `delete_canonical_memories_batch(uid: str, memory_ids: List[str], *, db_client: Any = None) -> List[str]`

Atomically tombstone a bounded set of complete canonical lineages.

Firestore transactions retry when any read document changes, so a concurrent
delete between validation and commit cannot leave a partially applied batch.
Derived-index cleanup runs after the authoritative transaction commits.
Search/vector/KG cleanup remains outbox-backed best effort, while review
rows are synchronously scrubbed because they may contain plaintext.

### `delete_all_canonical_memories(uid: str, *, db_client: Any = None) -> None`

### `delete_default_canonical_memories(uid: str, *, db_client: Any = None) -> None`

Privacy-delete default-access tiers while leaving Archive untouched (not_archive).

### `purge_canonical_derived_user_data(uid: str, *, db_client: Any = None) -> Dict[str, Any]`

Purge every user-fenced memory projection during account deletion.

Provider cleanup cannot depend on Firestore item enumeration: a prior
partial wipe may have removed the authoritative documents while leaving
old bare-ID or current user-scoped projections behind.

## Internal functions

### `_usable_evidence(evidence: Any) -> bool`

Hide source evidence that is inactive or has been redacted.

### `_payload_or_empty(value: object) -> Payload`

### `_bounded_memory_arguments(value: object) -> Dict[str, Any]`

Project only JSON-safe proposition arguments within the graph bound.

``MemoryItem.arguments`` is typed as a JSON-shaped mapping, but the
historical model predates a serialized-size validator on that field. Keep
the released MemoryDB projection bounded and fail closed for malformed or
oversized nested values rather than emitting an unbounded payload.

### `_snapshot_payload(snapshot: Any) -> Payload`

### `_clear_settled_promotion_route(promotion: Payload) -> Payload`

Return pending metadata without a stale terminal consolidation decision.

### `_canonical_lineage_root(item: MemoryItem, *, items_by_id: Dict[str, MemoryItem]) -> str`

Resolve one item to its authoritative alias target without trusting cycles.

### `_lineage_survivor_sort_key(item: MemoryItem, *, lineage_root: str) -> tuple[int, int, float, str]`

Prefer the Long-term canonical survivor, then the newest deterministic row.

### `_deduplicate_canonical_items(items: List[MemoryItem], *, lineage_context: Optional[List[MemoryItem]] = None) -> List[MemoryItem]`

Collapse default-read aliases without moving a lineage behind its freshest evidence.

### `_deduplicate_canonical_search_candidates(candidates: List[Payload], *, lineage_items_by_id: Dict[str, MemoryItem], survivor_items_by_id: Dict[str, MemoryItem]) -> List[Payload]`

Collapse alias lineages while preserving the best query position for each.

### `_canonical_search_result_sort_key(candidate: Payload) -> tuple[float, float, float, str]`

Make hybrid-score ties stable while allowing fresh unique Short-term evidence.

### `_coerce_scan_updated_at(value: datetime) -> datetime`

### `_canonical_scan_item_visible(item: MemoryItem, *, policy: MemoryAccessPolicy, now: datetime, include_pending_processing: bool, include_archive: bool, device_scope: str, client_device_id: Optional[str]) -> bool`

Apply list visibility predicates to one raw scan row without full-set loads.

### `_read_canonical_memory_item_for_lineage(uid: str, memory_id: str, *, db_client: Any, budget: Optional[ListReadBudget] = None) -> Optional[MemoryItem]`

Read one canonical document for lineage traversal without status filtering.

Snapshot/document id is the sole identity authority. Payload ``memory_id`` or
``uid`` mismatches fail closed. Non-active (superseded/hidden/tombstoned)
rows are returned so callers can traverse restricted intermediates.

### `_hydrate_bounded_ledger_search_items(uid: str, candidate_ids: Sequence[str], *, db_client: Any, policy: MemoryAccessPolicy, now: datetime, device_scope: str, client_device_id: Optional[str], budget: Optional[ListReadBudget] = None, owner_summary: bool = False) -> BoundedLedgerSearchHydration`

Hydrate provider candidates plus a bounded canonical lineage closure.

Ledger search must never turn a provider candidate into an account-wide
canonical collection scan. Candidate rows are read in one bounded batch;
each of at most twelve lineage hops reads only the next ids referenced by
that batch. Every point is checked against both the owning path and the
Firestore document id by the read-service seam.

### `_ledger_search_lineage_is_complete(item: MemoryItem, *, lineage_items_by_id: Dict[str, MemoryItem]) -> bool`

Require a candidate's canonical lineage to terminate in bounded data.

### `_canonical_scan_lineage_suppressed(item: MemoryItem, *, uid: str, db_client: Any, policy: MemoryAccessPolicy, now: datetime, include_pending_processing: bool, include_archive: bool, device_scope: str, client_device_id: Optional[str], budget: Optional[ListReadBudget] = None) -> bool`

Suppress a visible alias when a visible authoritative survivor wins.

Bounded identity-checked point-follow of ``canonical_memory_id`` /
``superseded_by`` (max ``_CANONICAL_SCAN_LINEAGE_MAX_HOPS``). Non-visible
superseded/hidden/tombstoned nodes are traversal-only. Never reloads the
full canonical set. Cycles stop the walk; payload id/uid mismatches fail
closed without inventing a survivor.

### `_ensure_control_state(uid: str, *, db_client: Any) -> MemoryControlState`

### `_ordered_capture_devices_from_evidence(raw_evidence: List[Payload]) -> tuple[List[str], Optional[str]]`

Unique capture device ids ordered by earliest evidence created_at, then list order.

### `_legacy_evidence_to_memory(evidence_data: Dict[str, Any], *, conversation_id: Optional[str]) -> MemoryEvidence`

### `_resolve_initial_tier_value(data: Dict[str, Any]) -> str`

### `_visibility_from_payload(data: Dict[str, Any]) -> str`

### `_user_asserted_from_payload(data: Dict[str, Any]) -> bool`

### `_conversation_extracted_claim(data: Dict[str, Any]) -> bool`

True only for conversation capture. Manual/API/integration writes skip the classifier.

### `_subject_scope_from_payload(data: Dict[str, Any]) -> str`

Keep source ownership attribution independent from the retired belief model.

### `_product_metadata_from_payload(data: Dict[str, Any]) -> Dict[str, Any]`

### `_attribution_override_from_payload(data: Dict[str, Any]) -> Dict[str, Any]`

Read bounded legacy provenance for rows written before the owner-flip retirement.

### `_relationship_to_user_from_payload(data: Dict[str, Any]) -> str`

### `_validate_memory_item_for_write(item: MemoryItem) -> MemoryItem`

### `_persist_memory_item(uid: str, item: MemoryItem, *, db_client: Any) -> None`

### `_evidence_items_from_payload(data: Dict[str, Any]) -> List[MemoryEvidence]`

### `_read_canonical_memory_item(uid: str, memory_id: str, *, db_client: Any, include_inactive: bool = False) -> Optional[MemoryItem]`

### `_canonical_extraction_apply_write(uid: str, data: Dict[str, Any], *, control: MemoryControlState, evidence_items: Optional[List[MemoryEvidence]] = None) -> tuple[CanonicalApplyWrite, str]`

### `_existing_identical_add_row(uid: str, *, result: ApplyResult, memory_id: str, data: Dict[str, Any], db_client: Any) -> Optional[MemoryItem]`

Resolve an add collision against an already-committed identical row.

Operation identity folds the observed head commit into the operation id, so
a duplicate submission is only replay-idempotent while the account head has
not moved. Re-sending the same memory after any other ledger write proposes
a fresh operation whose add then collides with the deterministically derived
row id. The requested row already exists with the same content, so the write
is complete rather than failed. A collision with different content — a
client-supplied id reused for new text — is still an error, and a row that
is no longer active keeps failing so a resurrected id can never masquerade
as a fresh create.

### `_is_live_identical_row(item: MemoryItem, content: Any) -> bool`

Whether a resend of ``content`` is already satisfied by ``item``.

### `_resolve_duplicate_add_row(uid: str, *, result: ApplyResult, memory_id: str, data: Dict[str, Any], db_client: Any) -> Optional[MemoryItem]`

Resolve an add collision, retrying briefly while the row is not readable yet.

The apply transaction observed the colliding row inside its own snapshot, but
a concurrent identical submission can return ``invalid_patch`` while the
winning write is still landing for a plain read — the exact residue behind
the 2026-09-11 ``canonical write failed`` family on chat/extraction writes.
Re-read briefly before failing so an identical resubmission resolves to the
existing row instead of surfacing a 500. Definitive conflicts — a row that
is not active, user-rejected, or carrying different content — return None on
every re-read and stay fail-closed.

### `_is_content_derived_memory_id(memory_id: Any, content: Any) -> bool`

### `_available_external_memory_id(uid: str, memory_id: str, content: Any, *, db_client: Any) -> str`

Return the row id an external create should write, given rows that already hold its identity.

External memory ids are derived from the submitted text, but a row keeps its
id when it is edited, superseded, or rejected. A resend of the original text
would then collide with a row that no longer holds it and fail the add on
every retry (#17296). The user does not have that text any more, so the
resend is a new memory and gets a fresh identity, as a re-add after delete
does. The reissued id is deterministic, so retrying the same resend still
lands on one row, and a row that does hold the text is reused.

### `_external_evidence_source_identity(evidence: MemoryEvidence) -> Dict[str, Any]`

Immutable identity fields that name the source an evidence id stands for.

### `_reissued_external_evidence(uid: str, evidence_items: List[MemoryEvidence], *, db_client: Any) -> List[MemoryEvidence]`

Mint a fresh evidence identity when an external submission reuses a taken one.

External evidence ids are derived from the submitted content, and evidence
source_state is monotonic per identity. Deleting a memory tombstones its
evidence, so re-adding the same text would otherwise reuse the tombstoned
identity and fail the apply source gate on every retry. The new submission is
a new source artifact and gets its own identity; the tombstone stays retired.
Conversation-sourced evidence keeps the retired identity: a deleted
conversation is a deleted source, not a fresh one.

### `_read_replacement_control(uid: str, *, db_client: Any) -> MemoryControlState`

### `_conversation_replacement_payload(uid: str, conversation_id: str, data: Dict[str, Any], *, source_generation: int) -> Dict[str, Any]`

### `_conversation_replacement_digest(uid: str, conversation_id: str, items: List[Dict[str, Any]]) -> str`

### `_backoff_before_replacement_retry(attempt: int, schedule: Sequence[float]) -> None`

Pause between conversation-replacement conflict rounds.

A zero or missing entry keeps the round immediate, which is what callers
that own an outer converging loop pass.

### `_apply_canonical_user_mutation(uid: str, memory_id: str, *, mutation_kind: str, build_patch: UserMutationPatchBuilder, operation_type: MemoryOperationType = MemoryOperationType.user_mutation, allow_ledger_migration: bool = False, review_resolution: Optional[CanonicalReviewResolution] = None, required_source_item: Optional[MemoryItem] = None, automated: bool = False, db_client: Any) -> Tuple[MemoryItem, MemoryItem]`

Apply one ordinary user mutation through the canonical transaction boundary.

### `_item_sourced_from_conversation(item: MemoryItem, conversation_id: str) -> bool`

### `_tombstone_memory_items_transaction(uid: str, memory_ids: List[str], *, db_client: Any, reason: str, expand_lineages: bool = False, not_found_error: type[ValueError] = CanonicalMemoryNotFoundError, authoritative_items: Optional[List[MemoryItem]] = None, review_resolution: Optional[CanonicalReviewResolution] = None) -> List[MemoryItem]`

Hold legal-hold authority across planning, commit, and privacy cleanup.

### `_tombstone_memory_items_under_gate(uid: str, memory_ids: List[str], *, db_client: Any, reason: str, expand_lineages: bool = False, not_found_error: type[ValueError] = CanonicalMemoryNotFoundError, authoritative_items: Optional[List[MemoryItem]] = None, review_resolution: Optional[CanonicalReviewResolution] = None) -> List[MemoryItem]`

Plan under a control fence, then journal one atomic privacy commit.

### `_privacy_tombstone_batches(items: List[MemoryItem]) -> List[List[MemoryItem]]`

Pack delete-all work under Firestore's exact transaction mutation cap.

### `_run_immediate_privacy_cleanup(uid: str, memory_id: str, *, db_client: Any, reason: str, include_review_queue: bool = True, preserve_source_replacement_receipts: bool = False) -> None`

Synchronously prove content-bearing derived copies are absent.

The projection outbox remains crash/retry authority, but an explicit
privacy operation must not acknowledge success while a provider still
retains plaintext or source identifiers.

### `_non_tombstoned_lineage_memory_ids(uid: str, requested_memory_ids: List[str], *, db_client: Any, not_found_error: type[ValueError], items: Optional[List[MemoryItem]] = None) -> List[str]`

Expand requested items to every non-tombstoned member of their lineages.

### `_retracted_source_completion_control(uid: str, conversation_id: str, *, db_client: Any) -> Optional[MemoryControlState]`

Control state proving this source has nothing left to retract.

Mirrors the double-read fence the replacement loop itself uses: the cohort
scan only counts when the account-global control did not move while it
ran. ``None`` means completion is unproven — callers must keep retrying
the real replacement instead of treating the source as retracted.

### `_already_retracted_result(uid: str, conversation_id: str, control: MemoryControlState, *, db_client: Any) -> Dict[str, Any]`

Recover the committed empty replacement, including cleanup identities.

A canonical retraction may commit and then fail required derived-data
cleanup. On retry the live source scan is empty, so the durable replacement
receipt is the only complete, content-free inventory of IDs that must be
scrubbed before success can be reported.

### `_retract_conversation_sourced_memories_under_gate(uid: str, conversation_id: str, *, db_client: Any = None, claim_destructive_gate: bool = True) -> Dict[str, Any]`

Atomically replace one conversation's complete source set with nothing.

Concurrent same-account canonical writes — parallel cascade deletes,
extractions, merges — all race the account-global control CAS inside
:func:`replace_conversation_sourced_memories`, whose three immediate
attempts exhaust under sustained contention (#11726). A retraction
converges instead of failing: after each conflict round it re-checks,
under the same double-read control fence, whether the source is already
empty. That covers both a peer worker that committed this retraction and
a repeat delete whose committed receipt went stale after another
conversation's replacement advanced the generation. A source that still
has live items after every bounded round keeps raising, so callers fail
closed with the conversation and its memories intact.

### `_delete_canonical_memory_under_gate(uid: str, memory_id: str, *, db_client: Any) -> List[str]`

### `_delete_canonical_memories_batch_under_gate(uid: str, memory_ids: List[str], *, db_client: Any) -> List[str]`

### `_delete_canonical_memories_matching(uid: str, *, db_client: Any = None, should_delete: Callable[[MemoryItem], bool], should_cleanup: Callable[[MemoryItem], bool], reason: str) -> None`
