# `database.batch_pipeline_privacy`

<small>`database/batch_pipeline_privacy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_privacy.py)</small>

Transactional privacy authority for batch intake, compute and projection.

All reads precede caller writes and use the customer-data transaction. The
hashed generation survives recursive account wipes and contains no content.

**`PROCESS_DECISIONS`** = `BoundedTTLCache()`

**`PROCESS_OWNERS`** = `BoundedTTLCache()`

**`OWNER_ID_CAP`** = `256`

**`STRUCTURAL_REASONS`** = `frozenset({BatchPrivacyReason.CONVERSATION_REDIRECT_CYCLE, BatchPrivacyReason.CONVERSATION_REDIRECT_MISSING, BatchPrivac`

**`MINT_DELAY_SECONDS`** = `2.0`

**`_MINT_MAX_PENDING`** = `10000`


## class `BatchPrivacyReason(str, Enum)`

- **`ACCOUNT_DELETED`** = `'account_deleted'`
- **`ACCOUNT_MISSING`** = `'account_missing'`
- **`DATA_PROTECTION_CHANGED`** = `'data_protection_changed'`
- **`PRIVACY_GENERATION_CHANGED`** = `'privacy_generation_changed'`
- **`CONVERSATION_REDIRECT_CYCLE`** = `'conversation_redirect_cycle'`
- **`CONVERSATION_FENCE_BUDGET`** = `'conversation_fence_budget'`
- **`CONVERSATION_DELETED`** = `'conversation_deleted'`
- **`RECORDING_PRIVACY_CHANGED`** = `'recording_privacy_changed'`
- **`CONVERSATION_REDIRECT_MISSING`** = `'conversation_redirect_missing'`
- **`RESULT_LEASE_LOST`** = `'result_lease_lost'`
- **`UNKNOWN`** = `'unknown'`

## class `BatchPrivacyBlocked(RuntimeError)`

A deleted, migrating or E2EE owner/source cannot accept server results.

### `__init__(self, *args, conversation_id: str | None = None)`

### `reason(self) -> BatchPrivacyReason`

`@property`

Bound telemetry even if a caller supplies an unsafe exception message.

## Functions

### `privacy_owner_key(uid: str) -> str`

### `matches_live_privacy_version(client: Any, uid: str, generation: int, version: tuple) -> bool`

The same writer fence and rollout admission used by the id-set memo.

### `read_batch_owner_snapshot(client: Any, transaction: Any, uid: str, *, conversation_ids: Iterable[str], expected_generation: int | None, snapshots: dict, read_budget) -> int`

`@metrics.with_batch_plan`

Read the live privacy decision and its rows inside a bounded read-only snapshot.

### `assert_batch_write_allowed(client: Any, transaction: Any, uid: str, *, conversation_ids: Iterable[str] = (), expected_generation: int | None = None, snapshots: dict | None = None, allow_token_mint: bool = True, read_budget = None, verified_out: set | None = None, live_version_out: list | None = None) -> int`

`@metrics.with_batch_plan`

Measure the authorizing decision; shadow always runs after live authority.

The nontransactional provider-STT preflight stays live. A decision the owner
memo (bpp_owner_memo) serves exports no rows for ids it has already certified;
unseen ids are walked live and their rows are exported, so a caller may get a
partial export. Shadow never publishes snapshots, raises its failure or
changes a decision.

``verified_out`` optionally receives every conversation document id this
check actually verified, redirect hops included. Callers use it to keep a
distinct-document budget across several checks without an export.
``live_version_out`` receives the token revision only after a successful
live walk that issued its reads without the negative cache.

### `schedule_token_mint(client, reference, uid: str) -> None`

### `mint_token(client, reference) -> bool`

Transactionally add a token to an owner that has none; True when one was written.

Re-reads inside the transaction and writes nothing when the owner is blocked,
purging or memo_blocked, or already carries a token (an authority writer won the
race). Writes ONLY the token fields as a masked update when the document exists. When
it never existed, it creates it with the token plus the defaults every reader already
applies to a missing document (generation 0, not blocked, not purging). The installed write
fence appends its own rotation in the same commit.

### `privacy_purge_patch(previous: dict, *, blocked: bool) -> dict`

### `advance_privacy_generation(client: Any, uid: str, *, blocked: bool) -> int`

Invalidate in-flight references before account/protection cleanup.

### `finish_privacy_purge(client: Any, uid: str, generation: int) -> None`

Reopen admission only after this exact protection purge converges.

### `erased_predecessors(client: Any, transaction: Any, namespace: str, owner_key: str, predecessor: str | None, watermark: str | None) -> list[Any] | None`

Read an erased ordering chain without skipping unfinished projections.

Caller TTLs returned receipts only after its cursor advance commits. A
bounded read budget fails closed; maintenance may advance in smaller steps.

## Internal functions

### `_assert_batch_write_allowed_memo(client: Any, transaction: Any, uid: str, *, conversation_ids: Iterable[str] = (), expected_generation: int | None = None, snapshots: dict | None = None, allow_token_mint: bool = True, read_budget = None, verified_out: set | None = None, live_version_out: list | None = None, owner_candidate: bool = False)`

### `_owner_store(owner_key, version, generation, certified_ids, user_sync_enabled, attempt, *, started) -> None`

Store one ALLOW walk as the owner's certified decision (never a BLOCK).

``started`` is when the authority walk began; every later reuse of this
entry — including grown unions — keeps it, so the 60s bound stays anchored
to the walk that actually read the authority documents.

### `_owner_decision(client: Any, transaction: Any, uid: str, *, ids: frozenset, expected_generation: int | None, version, authority_generation, snapshots: dict | None, read_budget, attempt, evidence, started: float, verified_out: set | None = None) -> int | None`

Serve one check from the owner-level memo; None when it cannot certify.

The certification rule is unchanged: THIS decision's fresh token read must
match the entry's token version and generation, and every conversation id
the entry has not certified under that token is verified live inside this
transaction (tombstone, conversation row, redirect chain, lane check)
before the decision is served. A served decision leaves ``snapshots`` empty
for already-certified ids; unseen ids are verified live here and their rows
are written into the caller's export.

### `_assert_batch_write_allowed_live(client: Any, transaction: Any, uid: str, *, conversation_ids: Iterable[str] = (), expected_generation: int | None = None, snapshots: dict | None = None, read_budget = None, privacy_snapshot: Any = None, walk_out: dict | None = None, verified_out: set | None = None, live_version_out: list | None = None) -> int`

Fence a mutation. Admission records the returned generation for replay.

Check all source IDs and assigned targets inside the mutation transaction:
choosing another target must never revive a deleted source. Unknown accounts
are denied even if their deletion marker has disappeared.

### `_verify_conversation_ids(client: Any, transaction: Any, uid: str, ids: Iterable[str], user_sync_enabled: bool, snapshots: dict | None, read, walk_out: dict | None = None, verified_out: set | None = None) -> None`

Check every source id (and its redirect chain) inside this transaction.

Shared by the live walk (which passes the user row it just read) and the
owner memo's new-id verification (which passes the token-certified user
sync default). Exports rows it reads into ``snapshots`` when given, and
reports every verified document id (redirect survivors included) into
``verified_out`` when given.

### `_mintable(snapshot) -> bool`

No usable token, and nothing that must keep the owner ineligible.

### `_mint_worker() -> None`
