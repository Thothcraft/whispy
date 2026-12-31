# `database.legal_holds`

<small>`database/legal_holds.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/legal_holds.py)</small>

Server-owned legal-hold and destructive-operation coordination.

Every supported destructive path and the legal-hold writer contend on the
same per-account gate document. This gives the system a real linearization
point: either an active hold is committed first and deletion cannot start, or
deletion owns the gate and a later hold placement is rejected until its
outcome is known. User-facing routes never write either authority document.

**`LEGAL_HOLDS_COLLECTION`** = `'legal_holds'`

**`LEGAL_HOLD_DELETION_GATES_COLLECTION`** = `'legal_hold_deletion_gates'`

**`LEGAL_HOLD_SCHEMA_VERSION`** = `'legal_hold.v1'`

**`LEGAL_HOLD_DELETION_GATE_SCHEMA_VERSION`** = `'legal_hold_deletion_gate.v1'`

**`_AUTHORIZED_ISSUERS`** = `frozenset({'admin', 'legal_hold_service'})`

**`_GATE_STATES`** = `frozenset({'running', 'failed', 'completed'})`

**`_DREAM_RETRYABLE_GATE_KINDS`** = `frozenset({'explicit_memory_deletion', 'retention_cleanup', 'audio_conversation_deletion'})`

**`GATE_STALE_AFTER_SECONDS`** = `6 * 60 * 60`

**`_OBSOLETE_WRITER_GATE_KIND`** = `'external_data_write'`

**`_GATE_WAIT_BACKOFF_SECONDS`** = `(0.1, 0.2, 0.4, 0.5)`

**`UNIT_BODY_SECONDS`** = `5.0`

**`UNIT_HOLD_SECONDS`** = `8.0`

**`UNIT_EXPIRY_SECONDS`** = `10.0`

**`UNIT_RELEASE_RETRY_SECONDS`** = `0.2`

**`UNIT_REMOTE_RESOLVE_ATTEMPTS`** = `2`

**`UNIT_REMOTE_RESOLVE_SECONDS`** = `3.0`

**`UNIT_REMOTE_CLEAR_SECONDS`** = `3.0`

**`UNIT_REMOTE_STUCK_SECONDS`** = `60.0`

**`_RELEASE_CONTENTION_ATTEMPTS`** = `5`

**`LEGAL_HOLD_EVENTS_SUBCOLLECTION`** = `'events'`

**`_HOLD_AUDIT_FIELDS`** = `frozenset({'ticket', 'reason', 'actor', 'agent', 'review_by'})`


## class `LegalHoldAuthorityUnavailable(RuntimeError)`

The server cannot prove that destructive deletion is permitted.

## class `LegalHoldActive(RuntimeError)`

A server/admin-owned active legal hold blocks destructive deletion.

## class `DestructiveOperationInProgress(RuntimeError)`

Another destructive operation owns the account gate.

## class `DestructiveGateTakeover(RuntimeError)`

The active holder lost its authority and must stop destructive work.

## class `UnitAuthority`

The account-gate authority of one bounded unit, for the destructive work done under it.

### `__init__(self, uid: str, kind: str, token: str, client: Any, ceiling: float | None)`

### `fence(self, transaction: Any) -> None`

Re-prove, in the caller's erasing transaction, no active hold and this unit's gate token.

### `remote(self, call: Callable[[], Any], *, target: str | None = None) -> Any`

Run one irreversible remote erasure without letting the gate change hands until its outcome is known.

The in-flight mark commits before the request is sent and keeps the gate
blocking (expiry ignored) until a definitive outcome clears it. An outcome
that stays unknown leaves the gate held: fail closed.

**Internal methods**

### `_after_call(self, seconds: float) -> Any`

### `_resolve(self, call: Callable[[], Any]) -> bool`

### `_clear(self) -> None`

## Functions

### `assert_account_deletion_permitted(uid: str, *, firestore_client: Any | None = None) -> None`

Point preflight for admission; irreversible work uses the transaction gate.

### `place_legal_hold(uid: str, *, issuer: str, active: bool = True, firestore_client: Any | None = None, now: datetime | None = None, audit: dict[str, Any] | None = None) -> None`

`@cache_writer('legal_hold_fence_cache')`

Server/admin-only legal-hold writer coordinated with destructive work.

``audit`` (operator paths) records who placed or released the hold, for
which ticket and why, on the hold document and as an append-only
``legal_holds/{uid}/events/{id}`` entry in the same transaction.

### `read_legal_hold(uid: str, *, firestore_client: Any | None = None) -> dict[str, Any] | None`

The validated hold document for ``uid``, or None when no hold was ever written.

### `list_legal_holds(*, active_only: bool = True, limit: int = 500, firestore_client: Any | None = None) -> list[dict[str, Any]]`

Hold documents with their uid, for operator review (bounded by ``limit``).

### `acquire_destructive_operation(uid: str, *, kind: str, token: str, firestore_client: Any | None = None, now: datetime | None = None, expires_at: datetime | None = None, max_attempts: int | None = None) -> None`

`@cache_writer('legal_hold_fence_cache')`

### `finish_destructive_operation(uid: str, *, kind: str, token: str, outcome: str, firestore_client: Any | None = None, now: datetime | None = None) -> None`

`@cache_writer('legal_hold_fence_cache')`

### `assert_destructive_gate_still_ours(uid: str, kind: str, *, token: str | None = None, firestore_client: Any | None = None) -> None`

Re-read gate authority immediately before each destructive chunk.

A caller that does not currently hold the gate in this context (legacy
helpers, test seams, sync-bridge paths that never claimed it) has nothing
to revalidate: this check is a takeover abort signal, not an authority
grant, so absence of an active gate is a no-op rather than a failure.
Callers that require held authority assert it separately with
``current_destructive_operation_token``.

### `assert_destructive_operation_transaction(transaction: Any, client: Any, *, uid: str, kind: str, token: str) -> None`

Revalidate hold plus matching gate inside an irreversible transaction.

### `assert_no_destructive_operation_transaction(transaction: Any, client: Any, *, uid: str) -> None`

Fence non-destructive writes against an in-flight destructive operation.

Reading the account gate in the same transaction as a canonical write
prevents that write from committing between a privacy tombstone and its
mandatory derived-data cleanup.  Completed/failed gates are historical
receipts and do not block later writes; malformed authority fails closed.

### `dream_gate_contention_retry_allowed(uid: str, *, firestore_client: Any | None = None, now: datetime | None = None) -> bool`

Allow Dream to retry only around short destructive operations, never account deletion.

### `same_kind_gate_running(uid: str, *, kind: str, firestore_client: Any | None = None) -> bool`

Lock-free read: a fresh running gate of ``kind`` holds the account (False if free, other, unreadable).

### `gate_busy_with_peer(error: BaseException, uid: str, *, kind: str, firestore_client: Any | None = None) -> bool`

Whether a failed acquisition of ``kind`` only lost to a same-kind peer (or contention on the gate).

Another kind (account wipe, retention, audio deletion), a legal hold, or an
unreadable gate is never "busy with a peer".

### `destructive_operation_gate(uid: str, *, kind: str = 'explicit_memory_deletion', firestore_client: Any | None = None, wait_seconds: float = 0.0, max_attempts: int | None = None) -> Iterator[str]`

`@contextmanager`

Acquire one account-wide gate, reusing it for nested deletion layers.

``wait_seconds`` bounds how long acquisition waits behind a running gate of
the same kind; zero keeps the fail-fast contract for every other caller.
``max_attempts`` caps the acquisition transaction's own contention retries.

### `mark_remote_erasure(uid: str, *, kind: str, token: str, inflight: bool, firestore_client: Any, target: str | None = None) -> None`

Record (or clear) that this unit has an irreversible remote erasure whose outcome is unknown.

### `stuck_remote_erasure(uid: str, *, kind: str, firestore_client: Any) -> tuple[str, str] | None`

(token, target) of a unit gate left held by a remote erasure whose outcome stayed unknown.

### `settle_stuck_remote_erasure(uid: str, *, kind: str, token: str, firestore_client: Any) -> bool`

Release a stuck unit gate once its remote erasure is proven settled (same gate token, still in flight).

### `remote_outcome_known(error: BaseException) -> bool`

Whether a failed remote call provably did not leave a request that could still apply.

Any HTTP response ends that request's server-side processing, and a call we
refused to send never started. Only a transport failure without a response
(timeout, reset, refused connection) is unknown.

### `settles_unknown_erasure(call: Callable[[], Any]) -> bool`

Re-issue the same generation-pinned delete; True only if it proves the earlier one can no longer act.

A return means the target is gone now (deleted, or already absent); a 412
means the pinned generation is no longer the live object. Either way the
earlier request, pinned to that generation, can only be a no-op. Any other
outcome (503, 403, timeout, refusal to send) says nothing about the earlier
request, so the erasure stays unresolved and the gate stays held.

### `bounded_destructive_unit(uid: str, *, kind: str = 'explicit_memory_deletion', wait_seconds: float = 0.0, firestore_client: Any | None = None) -> Iterator[UnitAuthority]`

`@contextmanager`

Hold the account gate for one short destructive unit.

Authority, not a timer, decides safety: every Firestore erasure re-proves
this unit's token and the absence of a hold inside its own transaction
(``UnitAuthority.fence``), and a remote erasure keeps the gate held until its
outcome is known (``UnitAuthority.remote``). The timers only bound latency:
body RPCs on deadline-bound clients get ``UNIT_BODY_SECONDS`` from the
winning acquisition attempt, the release the rest of ``UNIT_HOLD_SECONDS``,
and the gate document expires at ``UNIT_EXPIRY_SECONDS`` unless a remote
erasure is in flight, so a lost release cannot keep a foreground delete
waiting past its budget.

### `external_write_fence(uid: str, *, firestore_client: Any | None = None, transaction: Any | None = None) -> Iterator[None]`

`@contextmanager`

Fence one owner-scoped provider write against destructive operations.

A supplied transaction reads and locks both authorities through its commit;
nested writes reuse only that exact uid/client/transaction scope.
Without a transaction this takes no lock and writes
nothing: it performs two plain reads and raises when the account is being
deleted or a live destructive operation owns the gate. Concurrent provider
writes for one account therefore never contend with each other — the
exclusive gate is reserved for genuinely destructive work. The residual
race (a write already in flight when deletion begins) is closed by the
deletion side, which verifies its purges left nothing behind and fails
closed otherwise.

### `current_destructive_operation_token(uid: str, *, kind: str) -> str`

## Internal functions

### `_gate_wait_jitter() -> float`

### `_document(client: Any, path: str) -> Any`

### `_snapshot_payload(snapshot: Any, *, label: str) -> dict[str, Any] | None`

### `_validated_hold(snapshot: Any) -> dict[str, Any] | None`

### `_validated_gate(snapshot: Any) -> dict[str, Any] | None`

### `_gate_blocks(gate: dict[str, Any] | None, now: datetime, *, kind: str | None = None) -> bool`

Block live work of a different kind; untyped fences stay conservative.

### `_gate_owned_by_this_context(gate: dict[str, Any] | None, uid: str) -> bool`

The running gate is the one this request acquired: its own cleanup is not a rival writer.

### `_assert_hold_inactive(snapshot: Any) -> None`

### `_hold_audit_fields(audit: dict[str, Any] | None) -> dict[str, Any]`

### `_place_legal_hold_transaction(transaction: Any, client: Any, uid: str, issuer: str, active: bool, now: datetime, audit: dict[str, Any] | None = None, event_id: str | None = None) -> None`

`@transactional`

### `_acquire_destructive_operation_transaction(transaction: Any, client: Any, uid: str, kind: str, token: str, now: datetime, expires_at: datetime | None = None) -> None`

`@transactional`

### `_finish_destructive_operation_transaction(transaction: Any, client: Any, uid: str, kind: str, token: str, outcome: str, now: datetime) -> None`

`@transactional`

### `_blocking_gate_kind(client: Any, uid: str) -> str | None`

Kind of the fresh running gate for ``uid``; None when free; "" when unreadable.

### `_is_transaction_contention(error: BaseException) -> bool`

### `_acquire_with_same_kind_wait(uid: str, *, kind: str, token: str, client: Any, wait_seconds: float, expires_in: float | None = None, max_attempts: int | None = None) -> float`

Acquire, waiting out a running gate of the same kind for at most ``wait_seconds``.

Same-account deletes arrive in bursts (multi-select, client retries) and each
holds the gate for seconds, so a peer of the same kind is waited for instead
of answered with an immediate 409. Any other kind (account wipe, retention,
audio deletion), a legal hold, or an unreadable gate still fails at once.

### `_finish_through_contention(uid: str, kind: str, token: str, outcome: str, client: Any) -> None`

Release the gate; a release lost to waiter contention would otherwise pin it until stale.

### `_mark_remote_erasure_transaction(transaction: Any, client: Any, uid: str, kind: str, token: str, inflight: bool, now: datetime, target: str | None = None) -> None`

`@transactional`

### `_settle_remote_erasure_transaction(transaction: Any, client: Any, uid: str, kind: str, token: str, now: datetime) -> bool`

`@transactional`

### `_is_transport_error(error: BaseException) -> bool`

### `_release_bounded_unit(uid: str, kind: str, token: str, outcome: str, client: Any, deadline: float) -> None`
