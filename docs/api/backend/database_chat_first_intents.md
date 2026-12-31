# `database.chat_first_intents`

<small>`database/chat_first_intents.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/chat_first_intents.py)</small>

Durable Chat-first proactive intent state, separate from the chat journal.

**`INTENTS_COLLECTION`** = `'chat_first_proactive_intents'`

**`DEFERRALS_COLLECTION`** = `'chat_first_deferrals'`

**`STATE_COLLECTION`** = `'chat_first_proactive_state'`

**`DELIVERY_ATTEMPTS_COLLECTION`** = `'chat_first_delivery_attempts'`

**`DEAD_LETTERS_COLLECTION`** = `'chat_first_dead_letters'`

**`BUDGET_DOCUMENT`** = `'budget'`

**`_DEFERRAL_DUE_AFTER`** = `timedelta(hours=24)`

**`CONTINUOUS_DEFERRAL_BUDGET`** = `timedelta(days=7)`

**`TRANSIENT_DEAD_LETTER_REPAIR_AGE`** = `delivery_attempts.TRANSIENT_DEAD_LETTER_REPAIR_AGE`

**`FETCH_CANDIDATE_SCAN_MULTIPLIER`** = `2`

**`DEFERRAL_CANDIDATE_SCAN_LIMIT`** = `64`

**`UNACKNOWLEDGED_DEAD_LETTER_REASON`** = `delivery_attempts.UNACKNOWLEDGED_DEAD_LETTER_REASON`

**`KERNEL_FAILURE_DEAD_LETTER_REASON`** = `delivery_attempts.KERNEL_FAILURE_DEAD_LETTER_REASON`

**`TRANSIENT_DEAD_LETTER_REASONS`** = `delivery_attempts.TRANSIENT_DEAD_LETTER_REASONS`

**`TRANSIENT_DEATH_AFTER_REQUEUE_REASON`** = `'transient_death_after_requeue'`

**`MATERIALIZATION_REJECTION_BUDGET`** = `3`

**`UNACKNOWLEDGED_FETCH_BUDGET`** = `20`

**`STALLED_READY_AGE`** = `timedelta(hours=24)`

**`CAPTURE_RECEIPT_DELIVERY_WINDOW`** = `STALLED_READY_AGE`

**`STALE_CAPTURE_DEAD_LETTER_REASON`** = `'stale_capture_receipt'`

**`SUPERSEDED_CAPTURE_DEAD_LETTER_REASON`** = `'superseded_capture_receipt'`

**`PERMANENT_REJECTION_CODES`** = `frozenset({'invalid_intent', 'identity_conflict'})`

**`_SYNTHETIC_RECONCILIATION_RECEIPT_PREFIX`** = `'cfi_reconciled_'`


## class `IntentLifecycleEvent`

Decorators: `dataclass(frozen=True)`

- **`event`** = `str`
- **`source`** = `str`
- **`reason`** = `str`

## class `ReadyIntentBatch`

Decorators: `dataclass(frozen=True)`

- **`intents`** = `list[ProactiveIntent]`
- **`lifecycle_events`** = `tuple[IntentLifecycleEvent, ...]`
- **`stalled_source`** = `ProactiveIntentSource | None`

## class `DeferralReleaseBatch`

Decorators: `dataclass(frozen=True)`

- **`intents`** = `list[ProactiveIntent]`
- **`malformed_count`** = `int`

## class `ChatFirstIntentStoreError(RuntimeError)`

Base class for closed intent-store failures.

## class `ChatFirstIntentGenerationMismatch(ChatFirstIntentStoreError)`

## class `ChatFirstIntentDocumentGenerationMismatch(ChatFirstIntentStoreError)`

## class `ChatFirstMalformedDocument(ChatFirstIntentStoreError)`

## class `ChatFirstIntentConflictError(ChatFirstIntentStoreError)`

## class `ProactiveBudgetExhausted(ChatFirstIntentStoreError)`

## class `ProactiveIntentNotReady(ChatFirstIntentStoreError)`

## class `AgentJudgmentAdmission`

The one durable admission result that may precede a judge call.

A newly acquired reservation is the cost gate for a single judge call. An
already-pending reservation deliberately is *not* another admission: two
concurrent post-commit wakes for the same continuity key must not spend two
model calls while racing to create one intent.

Decorators: `dataclass(frozen=True)`

- **`existing_intent`** = `ProactiveIntent | None`
- **`newly_reserved`** = `bool`

## Functions

### `proactive_intent_id(uid: str, *, account_generation: int, source_key: str, continuity_key: str) -> str`

Return the canonical durable ID for one proactive intent identity.

### `proactive_deferral_id(uid: str, *, account_generation: int, continuity_key: str) -> str`

Return the canonical durable ID for one deferred question identity.

### `get_budget_state(uid: str, *, account_generation: int, now: datetime, firestore_client: Any = None) -> ProactiveBudgetState`

Read bounded accounting after the caller passed generation validation.

### `admit_agent_judgment(uid: str, *, continuity_key: str, subject: ChatFirstSubject, account_generation: int, now: datetime, firestore_client: Any = None) -> AgentJudgmentAdmission`

Atomically reserve one agent-tier evaluation before any provider call.

This is intentionally separate from ``create_intent``. It makes the
budget a genuine model-cost gate under concurrent wakes while allowing a
declined or failed judgment to release its reservation without consuming a
materialized turn.

### `release_agent_judgment_admission(uid: str, *, continuity_key: str, account_generation: int, now: datetime, firestore_client: Any = None) -> None`

Release an unused pre-judge reservation without touching an intent.

An existing intent owns its reservation until the local kernel receipt. A
retry after a provider failure or empty selection therefore remains safe
and idempotent.

### `create_intent(uid: str, *, source: ProactiveIntentSource, continuity_key: str, subject: ChatFirstSubject | None, blocks: list[ChatFirstBlockSpec], account_generation: int, now: datetime, firestore_client: Any = None) -> tuple[ProactiveIntent, bool]`

Idempotently persist an intent and atomically reserve agent-turn budget.

### `get_or_create_cold_start_intent(uid: str, *, source: ProactiveIntentSource, continuity_key: str, subject: ChatFirstSubject | None, blocks: list[ChatFirstBlockSpec], account_generation: int, now: datetime, firestore_client: Any = None) -> tuple[ProactiveIntent, bool]`

Persist exactly one generation-bound cold-start intent.

Cold-start richness is sampled only for the first writer. The stable ID is
deliberately independent of the selected rich/sparse source so a retry
after canonical data changes returns the original ready intent rather than
producing a second first-run experience.

### `has_cold_start_intent_created_on(uid: str, *, account_generation: int, date_value: date, firestore_client: Any = None) -> bool`

Whether this generation already used today's deterministic opener slot.

### `acknowledge_sparse_cold_start_sequence_terminal(uid: str, *, sequence_id: str, receipt_id: str, terminal_state: ColdStartSequenceTerminalState, account_generation: int, now: datetime, firestore_client: Any = None) -> ProactiveIntent`

Accept one local-journal terminal receipt for the sparse sequence.

The receipt is attached to the original cold-start intent so it cannot
become a client/operator completion flag. A sparse sequence remains active
through the crash window before its initial materialization receipt reaches
the server, then releases agent-tier judgment only after this terminal
journal fact is durably acknowledged.

### `has_active_sparse_cold_start_sequence(uid: str, *, account_generation: int, firestore_client: Any = None) -> bool`

Whether a sparse local-journal sequence can still own the Chat tail.

### `fetch_ready_intent_batch(uid: str, *, account_generation: int, limit: int = 8, exclude_block_types: set[str] | frozenset[str] | None = None, deferred_intent_ids: set[str] | frozenset[str] | None = None, now: datetime | None = None, firestore_client: Any = None) -> ReadyIntentBatch`

Fetch a priority batch while bounding poison retries and reconciling stable rows.

### `fetch_ready_intents(uid: str, *, account_generation: int, limit: int = 8, exclude_block_types: set[str] | frozenset[str] | None = None, now: datetime | None = None, firestore_client: Any = None) -> list[ProactiveIntent]`

Compatibility wrapper for callers that only consume the live intents.

### `record_materialization_rejection(uid: str, *, intent_id: str, code: str, account_generation: int, now: datetime, firestore_client: Any = None) -> tuple[ProactiveIntent | None, str | None]`

Record a typed kernel rejection and park deterministic poison within budget.

### `record_materialization_deferral(uid: str, *, intent_id: str, account_generation: int, now: datetime, firestore_client: Any = None) -> ProactiveIntent | None`

Record one explicit suppression without refunding an earlier fetch.

### `acknowledge_materialization(uid: str, *, intent_id: str, receipt_id: str, account_generation: int, now: datetime, firestore_client: Any = None) -> ProactiveIntent`

Accept a local-kernel receipt and atomically account for an agent turn.

### `record_deferral(uid: str, *, continuity_key: str, subject: ChatFirstSubject, question: QuestionCardSpec, account_generation: int, now: datetime, firestore_client: Any = None) -> tuple[DeferralReceipt, bool]`

Accept the kernel's idempotent deferral outbox record.

### `release_due_deferrals(uid: str, *, account_generation: int, now: datetime, subject: ChatFirstSubject | None = None, firestore_client: Any = None) -> DeferralReleaseBatch`

Release due or meaningful-subject-change deferrals exactly once.

Keep the pending/state and releaseability predicates in Firestore. A user's
deferral collection is unbounded, and streaming released or future rows on
every foreground wake turns old history into the hot path.

### `iter_ready_intent_ids(intents: Iterable[ProactiveIntent]) -> list[str]`

Small content-free helper for shape-only call-site accounting.

## Internal functions

### `_db(firestore_client: Any = None) -> Any`

### `_user_ref(uid: str, *, firestore_client: Any = None)`

### `_control_ref(uid: str, *, firestore_client: Any = None)`

### `_intent_ref(uid: str, intent_id: str, *, firestore_client: Any = None)`

### `_delivery_attempt_ref(uid: str, intent_id: str, *, firestore_client: Any = None)`

### `_dead_letter_ref(uid: str, intent_id: str, *, firestore_client: Any = None)`

### `_deferral_ref(uid: str, deferral_id: str, *, firestore_client: Any = None)`

### `_budget_ref(uid: str, *, firestore_client: Any = None)`

### `_stable_id(prefix: str, *parts: object) -> str`

### `_require_control(snapshot: Any, *, uid: str, account_generation: int) -> None`

### `_budget_from_snapshot(snapshot: Any, *, account_generation: int, now: datetime) -> ProactiveBudgetState`

### `_intent_from_snapshot(snapshot: Any) -> ProactiveIntent`

Load correctness-critical proactive state without treating corruption as absent.

### `_deferral_from_snapshot(snapshot: Any) -> ProactiveDeferral`

Load correctness-critical deferred-question state without a fallback.

### `_require_current_control(uid: str, *, account_generation: int, firestore_client: Any) -> None`

Fence read-only entry points before they inspect feature-specific rows.

### `_intent_payload(intent: ProactiveIntent) -> dict[str, Any]`

### `_intent_with_delivery_attempt(intent: ProactiveIntent, snapshot: Any) -> ProactiveIntent`

### `_reset_malformed_delivery_attempt(intent: ProactiveIntent, raw: dict[str, Any], *, now: datetime) -> dict[str, Any]`

### `_stable_chat_first_turn_id(intent_id: str) -> str`

### `_synthetic_reconciliation_receipt_id(intent_id: str) -> str`

### `_message_has_intent_identity(uid: str, intent_id: str, *, firestore_client: Any) -> bool`

Point-read the stable chat row and verify its embedded intent identity.

### `_is_capture_receipt(intent: ProactiveIntent) -> bool`

The plain "your conversation is ready" receipt, not a meeting-notes intent.

A desktop meeting carries a ``conversationLink`` under the same source and
keeps its own delivery contract; only the bare ``captureLink`` receipt is
the per-conversation notice that collapses.

### `_fetch_priority(intent: ProactiveIntent) -> int`

### `_advance_fetched_intent(uid: str, intent_id: str, *, account_generation: int, now: datetime, reconcile: bool, firestore_client: Any) -> tuple[ProactiveIntent | None, IntentLifecycleEvent | None]`

### `_dead_letter_malformed_intent(uid: str, intent_id: str, *, account_generation: int, firestore_client: Any) -> None`

Terminalize one still-active malformed row without racing a newer writer.

### `_requeue_transient_dead_letter(uid: str, intent_id: str, *, account_generation: int, now: datetime, firestore_client: Any) -> ProactiveIntent | None`

### `_retire_capture_receipt(uid: str, intent_id: str, *, account_generation: int, reason: str, now: datetime, firestore_client: Any) -> bool`

Terminalize one capture receipt that was never handed to a kernel.

Returns whether the row was retired. Everything is decided from a re-read
inside the transaction, because the caller's copy comes from a collection
scan that cannot see the sibling delivery-attempt document:

* A fetch does not change ``delivery_state`` for a normal intent -- it only
  increments ``fetch_count`` on that sibling -- so ``ready`` alone does not
  mean undelivered. A receipt some kernel is already holding is refused
  here and left to the unacknowledged-fetch budget, which is the existing
  owner of a delivery that never came back.
* The terminal record is written from the hydrated intent, so the dead
  letter keeps the fetch and deferral history rather than defaults.

### `_terminalize_malformed_deferral(uid: str, deferral_id: str, *, account_generation: int, firestore_client: Any) -> None`

Remove one still-pending poison row from the bounded due-query head.

### `_release_deferral_transaction(uid: str, deferred: ProactiveDeferral, *, account_generation: int, now: datetime, firestore_client: Any) -> ProactiveIntent | None`
