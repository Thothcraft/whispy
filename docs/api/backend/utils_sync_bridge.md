# `utils.sync.bridge`

<small>`utils/sync/bridge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/bridge.py)</small>

Replayable external bridge effects, always outside assignment transactions.

Ancestry is persisted with the transcript. Donor retraction that collides with
the exclusive destructive-operation gate is deferred onto the revision-fenced
receipt and retried on a later append; original audio and redirect tombstones
are never removed. Copy and checkpoint failures still propagate to the job
retry path.

## class `SyncBridgeAssignment(TypedDict)`

- **`id`** = `str`
- **`sync_relevance`** = `str`
- **`sync_merged_from`** = `NotRequired[list[str]]`
- **`private_cloud_sync_enabled`** = `NotRequired[bool]`

## class `SyncSegmentResponse(TypedDict)`

- **`new_memories`** = `set[str]`
- **`updated_memories`** = `set[str]`
- **`_merged`** = `NotRequired[dict[str, str | None]]`

## Functions

### `finish_sync_bridges(uid: str, conversation_id: str, *, audio_source_id: str | None = None, silent: bool = False, require_python_owner: bool = False) -> str`

`@read_origin('job:sync_operation_snapshot')`

### `resume_pending(uid: str, conversation_id: str, row: dict, context: dict | None) -> tuple[str, dict | None]`

Retain enrichment custody until the pending live identity can be settled.

None means this callback yielded (or transferred) its obligation. Visibility
expiry does not release merge custody while the capture remains active.

### `finish_sync_segment(uid: str, assigned: SyncBridgeAssignment, response: SyncSegmentResponse, lock: LockType, language: str | None, *, audio_source_id: str | None = None) -> None`

One completion point, after audio persistence; follow a concurrent bridge.

## Internal functions

### `_record_bridge_retraction(outcome: str, reason: str = 'none') -> None`

### `_deferred_retraction_reason(error: BaseException) -> str | None`

### `_record_refresh_deferred(reason: str, error: BaseException | None = None) -> None`

### `_bridge_source_defect(source: dict | None, survivor_id: str, lineage: list[str], load: Callable[[str], dict | None]) -> str | None`

Bounded reason a smart survivor's bridge source does not redirect at it, else ``None``.

Ordinary sync absorbs leave ancestors redirecting at an intermediate hop of
the same lineage. With chain repair on, a chain of tombstones that stays in
the survivor's ``sync_merged_from`` and ends at the survivor is accepted:
every hop's content already belongs to the survivor, and the next flatten
re-points the hops. Anything leaving the lineage still conflicts.

### `_record_contained_donor_shadow(outcome: ContainedDonorShadowOutcome) -> None`

Count one closed shadow outcome through the reason ratchet; never raises.

### `_shadow_contained_donor(uid: str, source: dict, target_id: str) -> None`

Count what the merge would do, then refuse; never assign or emit identity.

The counter and the log line carry only a closed outcome token. No uid,
conversation id, transcript text or note content is read into either.

A target read can raise (transcript decode, list read budget, decryption), so
the whole body is guarded: a shadow read failure counts ``outcome=error`` and
refuses, exactly where ``off`` would have returned the donor id.

### `_finish_pending_live_bridge(uid: str, conversation_id: str, *, require_python_owner: bool = False) -> str`

Retry the ordinary assignment transaction once live recording proof lands.

A pending hint never authorizes a merge by itself. Re-read both records;
assignment repeats all identity, privacy, revision and size fences.
