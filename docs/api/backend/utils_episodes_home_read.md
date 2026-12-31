# `utils.episodes.home_read`

<small>`utils/episodes/home_read.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/home_read.py)</small>

Client read projection with only retained, extant episode members.

**`MEMBER_FIELDS`** = `['recording', 'home_hidden', 'structured', 'user_title', 'data_protection_level', 'relevance_decision', 'discarded', 'de`

**`MEMBERS_CACHE_TTL_SECONDS`** = `60`

**`MEMBERS_CACHE_MAX_ENTRIES`** = `128`

**`MEMBERS_CACHE_MAX_IDS`** = `1000`

**`MEMBERS_FLIGHT_MAX_ENTRIES`** = `128`

**`MEMBERS_FLIGHT_MAX_IDS`** = `1000`


## class `_MembersFlight` *(internal)*

Decorators: `dataclass`

- **`future`** = `Future[dict[str, dict[str, Any]]]`
- **`accepting`** = `bool`

## Functions

### `list_episode_window(uid: str, start: datetime, end: datetime, *, limit: int = 50, cursor: str | None = None, firestore_client: Any = None) -> tuple[list[dict[str, Any]], str | None]`

Bounded Firestore page; use the canonical half-open ownership predicate.

Filter overlap/donors after advancing the storage cursor, so an empty page
still makes progress without scanning the entire window on every request.
Snapshot cursors include Firestore's implicit document-ID tie breaker.

### `wire_episode(episode: dict[str, Any] | None) -> dict[str, Any] | None`

Additive read fields, without changing the shared lifecycle service's wire helper.

### `project_episodes(uid: str, rows: list[dict[str, Any]], *, firestore_client: Any = None) -> list[dict[str, Any]]`

### `project_lookup(uid: str, episode: dict[str, Any] | None) -> dict[str, Any] | None`

One episode for the per-conversation lookup; it carries the same safety net as the list read.

A fully hidden episode projects to nothing but is still checked, so the composer clears its notes.
Lookups arrive one per conversation row, so a per-user budget caps distinct episodes queued across them.

### `schedule_missed_composes(uid: str, rows: list[dict[str, Any]], wires: list[dict[str, Any]]) -> int`

Safety net for the composer: a closed episode that is uncomposed, drifted, or whose visible
members changed since its compose (a direct discard or delete) gets one, at most a few per read.
A deferred late episode is left alone until its grace window ends. Returns how many were queued.

### `schedule_opened_compose(uid: str, episode: dict[str, Any] | None) -> bool`

The episode page was opened: a deferred late episode composes now, at most once per window.

### `project_episode(uid: str, episode: dict[str, Any] | None, *, members: dict[str, dict[str, Any]] | None = None, list_row: bool = False) -> dict[str, Any] | None`

## Internal functions

### `_read_members(uid: str, rows: list[dict[str, Any]], *, firestore_client: Any = None) -> dict[str, dict[str, Any]]`

Read prepared members, optionally accepting a snapshot up to 60 seconds old.

With episode_members_cache on, the same uid and member set reuse the map:
edits, deletions and visibility changes may remain stale until expiry. Hits
never extend the TTL; expired entries must read again (including on errors).
This memo is only a read projection, never authority for a mutation.
Cache misses share only calls enrolled before the owner starts fetching.
Later arrivals read fresh; single-flight never retains completed results.

### `_flight_event(result: str) -> None`

### `_fetch_members_coalesced(uid: str, ids: list[str], client: Any) -> dict[str, dict[str, Any]]`

Enroll only before the owner fetch starts, never into an older snapshot.

Closing enrollment under the map lock before _fetch_members ensures each
enrolled request began before the underlying read. An unfinished read may
already hold a snapshot predating a later request's completed deletion/edit;
that later request must bypass, even while preparation is still running.
The closed record stays until completion for bounded capacity accounting.

The owner fetches inline: no child executor job can queue behind its own
waiters. Nested reads bypass *all* flights to avoid self-waits and cycles
between keys. Sync-route cancellation cannot cancel another caller's read;
BaseException completion still wakes every waiter and permits a fresh retry.

### `_fetch_members(uid, ids, client, *, timeout = None)`

### `_contained_ids(rows: list[dict[str, Any]], wires: list[dict[str, Any]]) -> set[str]`

Closed episodes whose visible members another closed episode on the page already shows. Episodes
from before membership became singular (2026-10-30) can share members, and each would otherwise
get its own row and its own paid compose over the same speech.

### `_lookup_reserve(uid: str) -> float | None`

Claim one of the user's lookup schedules for this window atomically; refunded if nothing queues.

### `_lookup_refund(uid: str, claim: float) -> None`

Return this lookup's own reservation, never a concurrent lookup's.

### `_live(spent: list[float], now: float) -> list[float]`

### `_too_short_for_a_home_row(row: dict[str, Any]) -> bool`

A settled below-floor verdict stays off Home, regardless of age or duration.

List only: search, a direct link and Show discarded still reach it, and nothing is stored.
