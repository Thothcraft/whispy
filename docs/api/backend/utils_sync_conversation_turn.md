# `utils.sync.conversation_turn`

<small>`utils/sync/conversation_turn.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/conversation_turn.py)</small>

At most one fresh-lane job persists into one user's conversation at a time.

Concurrent fresh jobs for one conversation each ran the sync assignment
transaction and the bridge audio copy against the same documents and object
names, which surfaced as FirestoreContentionExhausted and GCS per-object 429s.
This turn reuses the sync run lock's Redis compare-and-delete lease (no new
store) around persistence and finalize only; STT stays parallel. It is a
throughput guard, not a correctness lock: the assignment transaction remains
authoritative, so a wait timeout or an unavailable Redis proceeds unserialized.
Backfill already runs one job per UID through the UID sequencer.

Kill switch: ``SYNC_FRESH_CONVERSATION_TURN=off``.

**`KEY_PREFIX`** = `'sync_fresh_conversation_turn:'`

**`TURN_TTL_SECONDS`** = `90`

**`TURN_WAIT_SECONDS`** = `15.0`

**`_POLL_SECONDS`** = `0.2`

**`_RELEASE_SCRIPT`** = `"\nif redis.call('get', KEYS[1]) == ARGV[1] then\n    return redis.call('del', KEYS[1])\nend\nreturn 0\n"`


## class `ConversationTurn`

Decorators: `dataclass(frozen=True)`

- **`key`** = `str`
- **`token`** = `str`

## Functions

### `enabled() -> bool`

### `turn_key(uid: str, conversation_id: str | None) -> str`

### `acquire(uid: str, conversation_id: str | None, lane: str, *, wait_seconds: float = TURN_WAIT_SECONDS, sleep: Callable[[float], None] = time.sleep, clock: Callable[[], float] = time.monotonic) -> ConversationTurn | None`

Wait for this conversation's fresh turn; ``None`` means proceed unserialized.

A new conversation (no candidate yet) takes no turn: a uid-wide key would
serialize every new capture for the user.

### `release(turn: ConversationTurn | None) -> None`

Best-effort compare-and-delete; on failure the TTL frees the turn.
