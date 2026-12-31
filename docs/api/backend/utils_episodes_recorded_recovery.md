# `utils.episodes.recorded_recovery`

<small>`utils/episodes/recorded_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/recorded_recovery.py)</small>

Route a capped capture's evidence once to each recorded-time episode window.

## class `RecoveryReceipts`

One walk's receipts, bound to its owner's CAS revision.

Refresh after another writer changes the owner; advance only after our own
successful CAS. Failed notes never add speculative consumption.

### `__init__(self, uid, conversation_id, collaborators, owner = None)`

### `invalidate(self)`

### `read(self, owner = None)`

### `committed(self, owner, receipts)`

## Functions

### `read_receipts(uid, moment, c, episode, consumption_owner)`

Read both namespaces once, preserving legacy adoption and revision checks.

### `unconsumed_moments(uid: str, conversation_id: str, moments: Iterable[MomentInput], collaborators: Any, *, receipts = None) -> Iterator[MomentInput]`

Read the receipts once for the whole walk: a long capture replays hundreds of finished batches,
and each would otherwise re-read the episode and every receipt shard just to skip itself.

### `record_walk(uid: str, episode_id: str, walk: Iterable[MomentInput], collaborators: Any, record_moment: Callable) -> str`

### `record_windows(uid: str, conversation_id: str, row: Mapping[str, Any], windows: Sequence[Mapping[str, Any]], collaborators: Any, record_moment: Callable, *, now) -> str`
