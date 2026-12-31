# `utils.account_cutover.coordinator`

<small>`utils/account_cutover/coordinator.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/account_cutover/coordinator.py)</small>

Resumable idempotent forward-migration coordinator seam.

LIFECYCLE: permanent

This coordinator owns checkpoint/manifest identity on the legacy side only. It
does not implement the destination backend, dual-write, or reverse
reconciliation. ``destination_backend_bound`` remains false until a later PR
binds an external importer.

Offline-queue protocol (accepted bounded loss): clients may ``drain`` only
while the account remains on the legacy plane (pre-migration fence). Entering
``migrating`` quarantines offline queues immediately because server enforcement
blocks product mutations and a client cannot honestly finish a drain.

**`_MAX_CHECKPOINT_TOKEN_LEN`** = `128`

**`CELL_CUTOVER_QUIESCE_SECONDS`** = `account_cutover_db.CUTOVER_IDLE_TTL_SECONDS + 5`


## class `CoordinatorResult`

Decorators: `dataclass(frozen=True)`

- **`record`** = `AccountCutoverRecord`
- **`created`** = `bool`
- **`resumed`** = `bool`

## class `AccountCutoverCoordinator`

Idempotent forward-migration coordinator for one account.

### `__init__(self, *, firestore_client: Any = None)`

### `prepare_offline_drain(self, uid: str, *, reason: str = 'prepare_offline_drain') -> AccountCutoverRecord`

Ask bridge clients to drain while the account is still on the legacy plane.

Drain is illegal once ``migrating`` begins because product mutations are
fenced. Undrained items after ``begin`` are accepted bounded loss.

### `begin(self, uid: str, *, data_plane: Literal['legacy', 'cell'] = 'cell', reason: str = 'begin_forward_migration') -> CoordinatorResult`

### `checkpoint(self, uid: str, *, phase: AccountCutoverCheckpointPhase, expected_checkpoint_token: Optional[str] = None, next_checkpoint_token: Optional[str] = None) -> AccountCutoverRecord`

### `bind_destination_product_generations(self, uid: str, *, ui_generation: int, api_generation: int, expected_account_generation: int) -> AccountCutoverRecord`

Advance ui/api generations only after an honest destination binding.

Until ``destination_backend_bound`` is true, these fields stay at the
legacy defaults and this seam refuses to invent a future product plane.

### `complete_to_new(self, uid: str, *, expected_account_generation: int) -> AccountCutoverRecord`

### `complete_to_migrated(self, uid: str, *, expected_account_generation: int) -> AccountCutoverRecord`

### `rollback_lossy(self, uid: str, *, expected_account_generation: int, stranded_new_data: bool = True) -> AccountCutoverRecord`

**Internal methods**

### `_persist_cas(self, uid: str, next_record: AccountCutoverRecord, *, expected_account_generation: int, expected_checkpoint_token: Optional[str] = None, require_existing: bool = False) -> AccountCutoverRecord`

## Functions

### `begin_forward_migration(uid: str, *, firestore_client: Any = None) -> CoordinatorResult`

### `apply_forward_checkpoint(uid: str, phase: AccountCutoverCheckpointPhase, *, firestore_client: Any = None, expected_checkpoint_token: Optional[str] = None) -> AccountCutoverRecord`

## Internal functions

### `_mint_checkpoint_token(explicit: Optional[str] = None) -> str`

Return a validated checkpoint token, minting a fresh one when omitted.

### `_rebuild_record(current: AccountCutoverRecord, **updates: object) -> AccountCutoverRecord`

Rebuild through model validation so Field constraints are enforced.
