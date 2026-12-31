# `utils.conversations.shared_chat`

<small>`utils/conversations/shared_chat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/shared_chat.py)</small>

**`_TRANSCRIPT_TRUNCATION_MARKER`** = `'[... transcript truncated at segment boundaries ...]'`

**`SUBJECT_MINUTE_LIMIT`** = `8`

**`ANONYMOUS_FREE_QUESTIONS`** = `3`

**`CONVERSATION_DAILY_LIMIT`** = `60`

**`ANONYMOUS_GLOBAL_MINUTE_LIMIT`** = `20`

**`ANONYMOUS_GLOBAL_DAILY_LIMIT`** = `3000`

**`SIGNED_USER_DAILY_LIMIT`** = `30`

**`SIGNED_GLOBAL_DAILY_LIMIT`** = `2000`

**`MINUTE_SECONDS`** = `60`

**`DAY_SECONDS`** = `24 * 60 * 60`

**`_ROLLING_LIMIT_LUA`** = `redis_db.r.register_script("\nlocal now_parts = redis.call('TIME')\nlocal now = tonumber(now_parts[1]) * 1000 + math.flo`


## class `SharedConversationUnavailable(Exception)`

### `__init__(self) -> None`

## class `PublicSharedChatRateLimited(Exception)`

### `__init__(self, retry_after: int, reason: str = 'subject_minute') -> None`

## class `PublicSharedChatRateLimiterUnavailable(Exception)`

## class `ResolvedSharedConversation`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`conversation`** = `dict[str, Any]`

## Functions

### `check_public_shared_chat_rate_limits(opaque_subject: str, *, rate_limit_check: Callable[[str, str, int, int], tuple[bool, int, int]] | None = None) -> None`

### `check_anonymous_shared_chat_daily_limits(opaque_subject: str, conversation_id: str) -> int`

Reserve all anonymous daily budgets before any conversation read.

### `check_signed_shared_chat_daily_limits(uid: str) -> str`

### `release_signed_shared_chat_daily_limits(uid: str, reservation: str) -> None`

Give a non-Omi identity its provisional signed slots back.

### `resolve_shared_public_conversation(conversation_id: str, *, owner_lookup: Callable[[str], str] | None = None, conversation_lookup: Callable[[str, str], dict[str, Any] | None] | None = None) -> ResolvedSharedConversation`

### `build_bounded_transcript(segments: Sequence[object], *, max_chars: int) -> str`

## Internal functions

### `_reserve_rolling_budgets(budgets: list[tuple[str, int, int, str]]) -> tuple[int, str]`

### `_render_segment_bounded(segment: object, *, max_chars: int, display: DisplayParticipants) -> tuple[str, bool]`
