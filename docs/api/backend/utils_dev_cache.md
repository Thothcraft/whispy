# `utils.dev_cache`

<small>`utils/dev_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dev_cache.py)</small>

Tiny, dependency-light cache of developer status (does a user hold at least
one developer API key).

This lives in its own module, separate from the heavyweight ``app_integrations``,
so the developer/dev-key router can invalidate it on a key change without pulling
the notification/LLM import chain into that lightweight surface. The proactive
notification cap exempts developers and is checked on every attempt, so caching
keeps the check off the Firestore hot path; the short TTL bounds staleness and the
explicit invalidate makes a create/delete take effect immediately.

## Functions

### `get_cached_developer(uid: str) -> Optional[bool]`

Cached developer status, or None when not cached.

### `set_cached_developer(uid: str, is_developer: bool) -> None`

### `invalidate_developer_cache(uid: str) -> None`

Drop a user's cached developer status so a dev-key create/delete takes
effect immediately instead of waiting out the TTL — otherwise a brand-new
developer could stay capped, or a just-revoked one stay exempt, until the
entry expires.
