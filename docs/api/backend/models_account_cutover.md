# `models.account_cutover`

<small>`models/account_cutover.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/account_cutover.py)</small>

Whole-account cohort cutover contracts.

Server-authoritative whole-account cutover state is distinct from universal memory
membership and task-intelligence workflow mode. Those remain domain fences;
this model owns the account-wide legacy → migrating → new transition plus the
accepted lossy rollback that can strand new-backend writes.

## class `AccountCutoverState(str, Enum)`

Legal whole-account cutover states.

``rolled_back_stranded`` records that the account returned to the legacy
data plane after ``new`` while acknowledging that new-backend writes may
remain stranded and are not automatically reconciled.

- **`legacy`** = `'legacy'`
- **`migrating`** = `'migrating'`
- **`new`** = `'new'`
- **`migrated`** = `'migrated'`
- **`rolled_back_stranded`** = `'rolled_back_stranded'`

## class `AccountCutoverClientState(str, Enum)`

Cutover state as released clients decode it.

``migrated`` (a cell cutover) is server-internal: routing is invisible to
clients, so the control projection reports it as ``legacy``.

- **`legacy`** = `'legacy'`
- **`migrating`** = `'migrating'`
- **`new`** = `'new'`
- **`rolled_back_stranded`** = `'rolled_back_stranded'`

## class `OfflineQueueInstruction(str, Enum)`

Server instruction for legacy offline/outbox queues on clients.

``drain`` is only legal before the migration fence (legacy plane still
writable). ``quarantine`` applies once the account enters ``migrating``.

- **`none`** = `'none'`
- **`drain`** = `'drain'`
- **`quarantine`** = `'quarantine'`

## class `AccountCutoverClientAction(str, Enum)`

Fail-closed client surface before product traffic.

- **`none`** = `'none'`
- **`force_upgrade`** = `'force_upgrade'`
- **`migration_maintenance`** = `'migration_maintenance'`

## class `AccountCutoverCheckpointPhase(str, Enum)`

Forward-migration checkpoint phases (legacy-side seam only).

- **`not_started`** = `'not_started'`
- **`inventory`** = `'inventory'`
- **`offline_queue_fenced`** = `'offline_queue_fenced'`
- **`exporting`** = `'exporting'`
- **`importing`** = `'importing'`
- **`verifying`** = `'verifying'`
- **`cutover_ready`** = `'cutover_ready'`
- **`completed`** = `'completed'`
- **`failed`** = `'failed'`
- **`paused`** = `'paused'`

## class `PlatformMinimumBuild(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`platform`** = `str`
- **`minimum_supported_build`** = `int`

## class `AccountCutoverManifestSummary(BaseModel)`

Opaque forward-migration manifest identity without user content.

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`manifest_id`** = `Optional[StableId]`
- **`schema_version`** = `int`
- **`checkpoint_phase`** = `AccountCutoverCheckpointPhase`
- **`checkpoint_token`** = `Optional[str]`
- **`destination_backend_bound`** = `bool`
- **`stranded_new_data`** = `bool`

## class `AccountCutoverRecord(BaseModel)`

Persisted server-authoritative cutover document.

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`schema_version`** = `Literal[1]`
- **`uid`** = `str`
- **`data_plane`** = `Optional[Literal['legacy', 'cell']]`
- **`state`** = `AccountCutoverState`
- **`account_generation`** = `int`
- **`ui_generation`** = `int`
- **`api_generation`** = `int`
- **`stranded_new_data`** = `bool`
- **`offline_queue_instruction`** = `OfflineQueueInstruction`
- **`checkpoint_phase`** = `AccountCutoverCheckpointPhase`
- **`checkpoint_token`** = `Optional[str]`
- **`manifest_id`** = `Optional[StableId]`
- **`destination_backend_bound`** = `bool`

### `persisted_payload(self) -> dict[str, object]`

## class `AccountCutoverControl(BaseModel)`

Authenticated bootstrap/control projection for bridge clients.

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`schema_version`** = `Literal[1]`
- **`state`** = `AccountCutoverClientState`
- **`account_generation`** = `int`
- **`ui_generation`** = `int`
- **`api_generation`** = `int`
- **`client_action`** = `AccountCutoverClientAction`
- **`offline_queue_instruction`** = `OfflineQueueInstruction`
- **`stranded_new_data`** = `bool`
- **`legacy_writes_allowed`** = `bool`
- **`product_traffic_allowed`** = `bool`
- **`auth_bootstrap_reachable`** = `bool`
- **`minimum_supported_builds`** = `tuple[PlatformMinimumBuild, ...]`
- **`migration`** = `AccountCutoverManifestSummary`

## class `AccountCutoverTransitionRequest(BaseModel)`

Operator/coordinator transition request (internal seam).

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`data_plane`** = `Optional[Literal['legacy', 'cell']]`
- **`target_state`** = `AccountCutoverState`
- **`expected_account_generation`** = `int`
- **`next_account_generation`** = `Optional[int]`
- **`stranded_new_data`** = `Optional[bool]`
- **`offline_queue_instruction`** = `Optional[OfflineQueueInstruction]`
- **`checkpoint_phase`** = `Optional[AccountCutoverCheckpointPhase]`
- **`checkpoint_token`** = `Optional[str]`
- **`manifest_id`** = `Optional[StableId]`
- **`reason`** = `str`
