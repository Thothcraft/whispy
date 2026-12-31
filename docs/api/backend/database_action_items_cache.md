# `database.action_items_cache`

<small>`database/action_items_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/action_items_cache.py)</small>

Read-free repeat polls for ``GET /v1/action-items``.

Why this module exists
----------------------
``action_items_list`` was 48.8% of every billable Firestore document read in the
project (~$328/day) before #12258 exempted the ``action_items:list`` policy from
``RATE_LIMIT_BOOST`` and restored its 12/min per-uid cap. That cut the *frequency*
of the stale ``omi-windows`` hot loop from ~97 req/min to 12 and took the family
from ~6,600 docs/sec to ~690 docs/sec (24h mean, 2026-09-02).

What is left is not frequency, it is *fan-out*: the surviving traffic is a small
number of large-backlog accounts, and documents-per-operation rose from 54.5 to
~223 because the cheap requests are the ones the cap removed. Each remaining
allowed poll re-reads a whole backlog that did not change. A per-uid response
cache keyed on a write-bumped version turns those repeats into zero Firestore
reads, which is the only thing that moves this line further without asking a
client fleet we cannot observe to update.

Design
------
* **Key** — ``ail:{uid}:{version}:{query fingerprint}``. The version is a per-uid
  counter bumped by every action-item write, so a write invalidates every cached
  page for that user in one ``INCR`` with no key enumeration and no per-mutation
  invalidation list to keep in sync.
* **TTL is the safety net, not the mechanism.** If a writer is ever added that
  forgets to bump the version, the worst case is bounded staleness of
  ``ACTION_ITEMS_LIST_CACHE_TTL_SECONDS`` (default 30s), not a permanently wrong
  list. The version key's own TTL is deliberately far longer than any response
  TTL so a version cannot expire back onto a live cached entry.
* **Fail-open.** Redis is fail-open for first-party paths (backend/AGENTS.md).
  Every helper here swallows Redis errors and reports "no cache", which degrades
  to today's behaviour — a Firestore read — never to a wrong answer.
* **ETag** is derived from the cached body, so a client that sends
  ``If-None-Match`` gets a 304 with no body and no Firestore read.

Rollback: ``ACTION_ITEMS_LIST_CACHE_TTL_SECONDS=0`` disables the cache entirely
(reads go straight to Firestore) without a deploy of new code.

**`_TTL_MAX_SECONDS`** = `300`

**`_TTL_DEFAULT_SECONDS`** = `30`

**`_PAGE_LEVER_DEFAULT_TTL_SECONDS`** = `120`

**`_VERSION_TTL_SECONDS`** = `7 * 24 * 3600`

**`_VERSION_KEY_PREFIX`** = `'ail:ver'`

**`_ENTRY_KEY_PREFIX`** = `'ail'`


## Functions

### `list_cache_ttl_seconds(uid: str = '') -> int`

Read the TTL at call time so the env var is a live operational knob.

### `bump_action_items_list_version(uid: str) -> None`

Invalidate every cached list page for ``uid``.

Called from the write paths in ``database.action_items`` after the Firestore
mutation has committed. Fail-open: a Redis outage means the cache simply
keeps serving until its short TTL expires.

### `get_action_items_list_version(uid: str) -> Optional[int]`

Current invalidation version, or ``None`` when Redis cannot answer.

``None`` means "do not use the cache for this request" — it is not the same
as version 0, which is a legitimate never-written-yet user.

### `list_cache_key(uid: str, version: int, params: Dict[str, Any]) -> str`

Address one list page. Params are hashed so the key length is bounded.

### `compute_etag(body: Dict[str, Any]) -> str`

Weak ETag over the exact bytes the route would return.

### `read_cached_list(key: str) -> Optional[Dict[str, Any]]`

Return ``{"etag": str, "body": dict}`` or ``None``. Never raises.

### `write_cached_list(key: str, *, body: Dict[str, Any], etag: str, ttl: int) -> None`

Store one list page. Never raises; a failed write just means a later miss.

### `if_none_match_matches(header_value: Optional[str], etag: str) -> bool`

RFC 9110 If-None-Match comparison (weak comparison, ``*`` matches).

## Internal functions

### `_redis()`

`@lru_cache(maxsize=1)`

Lazy, bounded I/O for every best-effort cache operation.

### `_version_key(uid: str) -> str`
