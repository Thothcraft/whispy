# `database.home_feed`

<small>`database/home_feed.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/home_feed.py)</small>

Side-effect-free compact feed and explicit bounded projection preparation.

Initial coverage walks document IDs, never a guessed created-time window. After
coverage, content-free dirty ownership receipts drive incremental preparation.
A source mutation and coverage invalidation share the existing Commit fence.

**`PREPARE_LIMIT`** = `50`

**`MAX_MEMBERS`** = `512`

**`MEMBERS_PER_PREPARE`** = `40`

**`MAX_PREPARE_READS`** = `400`

**`MAX_PREPARE_BYTES`** = `2 * 1024 * 1024`

**`FEED_FIELDS`** = `['home_sort_at', 'home_display', 'home_display_version', 'home_projection_schema', 'home_visible', 'home_standalone', 'h`

**`CONVERSATION_FIELDS`** = `['v3_derived', 'recording', 'home_hidden', 'id', 'started_at', 'created_at', 'recorded_start', 'recorded_end', 'finished`

**`EPISODE_FIELDS`** = `['id', 'created_at', 'started_at', 'recorded_start', 'recorded_end', 'last_activity_at', 'closed_at', 'status', 'convers`

**`WORK`** = `Counter('omi_home_feed_preparation_documents_total', 'Explicit preparation reads and writes', ['kind'])`

**`FEED_WORK`** = `Counter('omi_home_feed_work_total', 'Compact feed units', ['kind'])`

**`FEED_LATENCY`** = `Histogram('omi_home_feed_seconds', 'Compact feed request latency')`

**`FEED_OUTCOME`** = `Counter('omi_home_feed_requests_total', 'Compact feed request results', ['outcome'])`


## class `PreparationRequired(RuntimeError)`

## class `AccountUnavailable(RuntimeError)`

## class `PreparationTooLarge(RuntimeError)`

## Functions

### `prepare(uid: str, *, firestore_client: Any = None) -> dict[str, Any]`

One bounded transaction; only called by explicit authenticated POST.

At most 50 requested source/receipt candidates, 40 member snapshots, 400 requested document reads
and 400 derived writes. Stop at a 2 MiB processed-JSON target, allowing a
final selected document after a 3 MiB pre-read ceiling. JSON expansion
means this is not a wire-byte bound. An 8 MiB protobuf guard bounds the
staged Commit. Unconsumed work remains in content-free dirty receipts.

### `feed(uid: str, *, limit: int = 50, cursor: str | None = None, episodes_admitted: bool = True, firestore_client: Any = None)`

`@FEED_LATENCY.time()`

## Internal functions

### `_user(client, uid)`

### `_control(user)`

### `_visible(row, *, episode_member = False)`

### `_retained(episode)`

### `_revision(snapshot)`

### `_member_home_version(row)`

### `_legacy_episode_display(uid, row)`

Decode saved legacy display only during explicit, member-validated preparation.

### `_conversation_projection(uid, row)`
