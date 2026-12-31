# `database.episode_timeline`

<small>`database/episode_timeline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/episode_timeline.py)</small>

Metadata-only recorded-time lookup and serialized historical attachment.

**`PAGE_LIMIT`** = `128`

**`F_JOIN_CANDIDATE_LIMIT`** = `2`

**`FIELDS`** = `('started_at', 'recorded_end', 'closed_at', 'last_activity_at', 'status', 'close_reason', 'state_version', 'recorded_mer`


## Functions

### `recorded_candidates(uid: str, started: datetime, finished: datetime, *, firestore_client: Any = None, transaction: Any = None, candidate_limit: int = PAGE_LIMIT) -> list[dict[str, Any]]`

### `recorded_end(episode)`

Explicit closes own their recorded window; quiet padding is not speech.

### `check_window(transaction, client, uid, episode, *, rows = None, fence_row = None, candidate_limit = PAGE_LIMIT)`

Serialize live writes with recorded attachment; reject overlapping windows.

### `attach_existing_recorded(uid, conversation_id, source, started, finished, *, episode_id, choose, firestore_client = None)`

Claim the occasion proved by relevance, or fail before any write.

No new episode, repartition, notes generation or live navigation change.
Membership and the conversation's reverse field share the timeline CAS.

### `attach_recorded(uid: str, conversation_id: str, source: str | None, started: datetime, finished: datetime, *, choose: Callable, new_episode: dict[str, Any], firestore_client: Any = None, attach_row: Any = None, pending_at: datetime | None = None, deadline_floor: datetime | None = None, detach_from: str | None = None, admission: bool = False) -> dict[str, Any] | str`

Place a capture once. Its owner never changes when the capture spans a cap.

The episode's recorded window stops at four hours or the next occasion;
the next episode starts only with a different conversation.

### `detach_recorded(uid: str, conversation_id: str, *, episode_id: str, firestore_client: Any = None) -> bool`

Remove an admission-time provisional member from the episode it joined.

Only the admission attach's provisional membership may be detached: the
member must still be pending transcription with no projected transcript, and
the episode must keep at least one other member. A transcribed member never
moves, and an episode is never left empty. The recorded-timeline fence
serializes this with every other membership writer, so a concurrent attach
either wins the link first (and this returns False) or sees the removal.

### `member_episodes(uid: str, conversation_id: str, *, firestore_client: Any = None) -> list[dict[str, Any]]`

Only the canonical owner; a capture crossing a cap never gains another membership.

### `resume_recorded(uid, episode_id, at, *, expected_version, choose: Callable, firestore_client = None)`

Only fresh live speech can resume a silence-closed recorded occasion.

A sync intake never calls this. The current-pointer and timeline fences
prevent a concurrent live open from being overwritten by the resume.

### `between(uid: str, start: datetime, end: datetime, *, firestore_client: Any = None) -> list[dict[str, Any]]`

Complete ordered time-index scan using the automatic started_at index.

Paginate rather than silently dropping episodes after PAGE_LIMIT. Only the
selected overlapping rows are decrypted by the service. No composite index.

### `repointed_members(episode, donor_id, survivor_id)`

Transfer recorded evidence with a conversation absorption, in the same CAS.

## Internal functions

### `_attach_recorded_window(uid: str, conversation_id: str, source: str | None, started: datetime, finished: datetime, *, choose: Callable, new_episode: dict[str, Any], firestore_client: Any = None, expected_episode_id: str | None = None, transaction: Any = None, candidates: Callable | None = None, fence_row: Any = None, pending_at: datetime | None = None, deadline_floor: datetime | None = None, detach_from: str | None = None) -> dict[str, Any]`

### `_detach_plan(transaction, client, uid, conversation_id, episode_id)`

Read a movable provisional membership and return ``(ref, updated_owner)``.

Reads only, so the caller can apply the write after its own read phase. The
live path owns a live episode's membership, and the current pointer is never
a provisional owner, so both are refused.
