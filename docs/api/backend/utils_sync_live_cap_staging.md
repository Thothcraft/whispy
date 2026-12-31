# `utils.sync.live_cap_staging`

<small>`utils/sync/live_cap_staging.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_cap_staging.py)</small>

Short durable fragments, composed into one immutable minute source.

Only staging rows may grow. A transaction serializes append, writer expiry and
seal under both privacy authorities. Published held sources never change.

**`FRAGMENT_SECONDS`** = `15`

**`MAX_FRAGMENTS`** = `4`

**`MAX_FRAGMENT_BYTES`** = `32 * 1024`

**`WRITER_SECONDS`** = `120`

**`_STAGING_APPEND_ATTEMPTS`** = `3`

**`_FRAGMENT_CLAIMS`** = `'stt_cap_fragment_claims'`


## class `SourceSealed(RuntimeError)`

An expired writer must start a new source for a never-committed fragment.

## Functions

### `late_hold_identity(fragment_identity: str) -> str`

Seal a late fragment to its own object.

The fragment blob is ``chunks/{uid}/cap-held/{fragment}.opus.enc``. Using
that same id as the hold id makes seal compose onto the fragment and then
delete it as a part.

### `append(uid: str, path: str, group: Publication, fragment: Publication, metadata: dict, seconds: float, *, emergency: bool = False) -> dict`

### `cleanup(uid: str, ref: Any) -> None`

### `seal(uid: str, identity: str, *, expired_only: bool = False) -> bool`

## Internal functions

### `_fragment_claim_ref(uid: str, fragment_id: str) -> Any`

### `_fragment_claim(identity: str, fragment_id: str) -> dict`

### `_claim_set_digest(fragment_ids: list[str]) -> str`

### `_compose_target(bucket: Any, uid: str, identity: str, fragment_ids: list[str]) -> Any`

The seal destination names its claim set.

Compose runs before the claim transaction commits. A retry that lost a
fragment to another row claims a smaller set; it must not reuse a composite
built from the wider set, or the manifest describes fewer bytes than the
object holds. The same set on the same row resolves to the same object, so
a plain retry still reuses its immutable destination.

### `_hold_identity(ref: Any) -> str`

### `_counted_seconds(row: dict, parts: list[dict], claimed: list[dict]) -> float`

Use the row total when this seal owns every fragment.

A partial overlap has no per-fragment total stored on the row. Frames and
sample rate are already on the part, and they are what the row total was
built from.

### `_drop_unpublished_targets(bucket: Any, uid: str, identity: str, part_ids: list[str], claimed_ids: list[str]) -> None`

Remove composes this row published before losing fragments to another row.

Claims are never released, so every destination an earlier attempt of this
row composed names a proper superset of what it can still claim, and no
committed manifest names it. Only this row's seal destinations are
candidates, never a fragment source. At most 2**MAX_FRAGMENTS - 1 names.

### `_leave_for_redrive(error: BaseException, ref: Any) -> bool`

Keep the socket up only when the fragment row is already durable.
