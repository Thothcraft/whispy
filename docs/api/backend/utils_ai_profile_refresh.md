# `utils.ai_profile_refresh`

<small>`utils/ai_profile_refresh.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/ai_profile_refresh.py)</small>

Backend-owned AI user profile: source selection, cadence and the canonical write.

``users/{uid}.ai_user_profile`` is the one profile every surface reads (desktop chat and
assistants, the notes agent, MCP, owner-name fallback). The backend selects the sources
itself, runs ``utils.llm.ai_user_profile`` and writes the field; clients only read it,
edit it (``source=user_edit``) or seed it (``source=exploration``). There is no history:
the stored text, including a user's edit, is the past profile the next synthesis
consolidates, so knowledge accumulates and corrections carry forward.

Cadence: ``schedule_refresh`` runs after a processed conversation and when a client reads
the profile. It is a no-op unless the last backend refresh is older than
``REFRESH_AFTER``; at most ``MAX_CONCURRENT_AUTOMATIC`` automatic refreshes run per process,
so they never occupy more than that many postprocessing workers, and a skipped one is
retried by the next trigger. A refresh then needs the owner's hourly automatic cooldown
key (so a failure is not retried in a loop), the short in-progress lock that it shares
with the explicit route, and generated-compute admission. Redis errors fail closed.
``AI_PROFILE_BACKEND_REFRESH_ENABLED=false`` stops automatic refreshes; the explicit
``POST /v1/users/ai-profile/refresh`` keeps working under its own fail-closed rate limit.

**`KILL_SWITCH_ENV`** = `'AI_PROFILE_BACKEND_REFRESH_ENABLED'`

**`REFRESH_AFTER`** = `timedelta(hours=20)`

**`CONVERSATION_DAYS`** = `7`

**`MEMORY_LINES`** = `100`

**`TASK_LIMIT`** = `50`

**`CONVERSATION_LIMIT`** = `20`

**`MESSAGE_LIMIT`** = `30`

**`SOURCE_BACKEND`** = `'backend'`

**`SOURCE_USER_EDIT`** = `'user_edit'`

**`IN_PROGRESS_TTL_SECONDS`** = `10 * 60`

**`AUTOMATIC_COOLDOWN_SECONDS`** = `60 * 60`

**`MAX_CONCURRENT_AUTOMATIC`** = `2`


## class `RefreshError(Exception)`

Typed outcome of an explicit refresh; ``code`` is the HTTP detail string.

### `__init__(self, code: str)`

## Functions

### `automatic_refresh_enabled() -> bool`

### `is_stale(profile: Optional[dict], now: Optional[datetime] = None) -> bool`

### `collect_sources(uid: str, now: Optional[datetime] = None) -> profile_llm.ProfileSources`

### `refresh_now(uid: str) -> dict`

Explicit refresh for the owner. Caller has already passed compute admission.

### `refresh_if_stale(uid: str) -> str`

Automatic refresh; returns an outcome label and never raises.

### `schedule_refresh(uid: str, profile: Optional[dict] = None, *, known: bool = False) -> bool`

Queue an automatic refresh if the profile looks stale and a process slot is free.

``known`` means ``profile`` is the caller's current read (``None`` = no profile), which
saves a cache read. Never blocks and never raises; returns whether work was queued.

## Internal functions

### `_parse_time(value: Any) -> Optional[datetime]`

### `_safe(name: str, uid: str, read) -> list[str]`

### `_memories(uid: str) -> list[str]`

### `_tasks(uid: str) -> list[str]`

### `_goals(uid: str) -> list[str]`

### `_conversations(uid: str, now: datetime) -> list[str]`

### `_messages(uid: str) -> list[str]`

### `_generate(uid: str) -> tuple[dict, bool]`

Synthesize and write; returns (stored profile, written). Raises ``RefreshError`` without writing.

### `_release_in_progress(uid: str) -> None`

### `_run_scheduled(uid: str) -> None`
