# `database.x_posts`

<small>`database/x_posts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/x_posts.py)</small>

Raw storage for X (Twitter) posts ingested by the X connector.

Unlike the legacy persona flow (which fetched tweets, distilled a few memories,
and threw the raw tweets away), the X connector keeps every post as a
first-class source item under `users/{uid}/x_posts`. Documents are keyed by the
tweet id so re-syncs are idempotent (a post is never stored twice). Memory
extraction + vector indexing run on top of this raw store, mirroring how
conversations are kept raw and then mined for memories.

**`MEMORY_EXTRACTION_PENDING`** = `'pending'`

**`MEMORY_EXTRACTION_COMPLETED`** = `'completed'`

**`KIND_TWEET`** = `'tweet'`

**`KIND_BOOKMARK`** = `'bookmark'`

**`KIND_LIKE`** = `'like'`


## Functions

### `save_x_posts(uid: str, posts: List[Dict[str, Any]]) -> int`

Idempotently store raw X posts. Returns the number of NEW posts written.

Each post dict must contain at least: id (tweet id, str), text, created_at,
kind. We dedupe on the document id (the tweet id), so calling this repeatedly
with overlapping pages only ever inserts each post once.

### `get_pending_memory_extraction_posts(uid: str, limit: int = 200) -> List[Dict[str, Any]]`

Return one bounded, stable batch of raw posts not yet mined for memories.

Rows created before this ledger field are intentionally pending: replaying
source rows incrementally is safer than silently treating a historical raw
import as successfully extracted.

### `mark_memory_extraction_completed(uid: str, post_ids: List[str]) -> None`

Acknowledge extraction only after its canonical/legacy memory writes succeed.

### `get_x_posts(uid: str, limit: int = 100, kind: Optional[str] = None) -> List[Dict[str, Any]]`

Return stored posts, newest first. Optionally filter by kind.

A kind filter + order_by would require a composite index, so when filtering
by kind we use the single-field equality query (auto-indexed) and sort in
Python — post volumes per user are small enough for this to be cheap.

### `get_x_posts_by_ids(uid: str, ids: List[str]) -> List[Dict[str, Any]]`

Fetch specific posts by id (used by semantic search to hydrate matches).

### `count_x_posts(uid: str) -> int`

Total number of stored X posts for the user.

### `get_newest_tweet_id(uid: str) -> Optional[str]`

Highest stored tweet id for incremental sync (X `since_id`).

Tweet ids are snowflake ids — lexicographically larger ids are newer once
zero-padded, but they're numeric strings of equal-ish length so we compare
as ints to be safe.

## Internal functions

### `_posts_ref(uid: str) -> Any`
