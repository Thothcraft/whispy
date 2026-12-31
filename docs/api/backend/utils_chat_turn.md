# `utils.chat_turn`

<small>`utils/chat_turn.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/chat_turn.py)</small>

Chat turn service shared by the app route and messaging workers.

**`APP_TURN_ACQUIRE_ATTEMPTS`** = `4`

**`APP_TURN_ACQUIRE_WAIT_SECONDS`** = `0.25`


## class `TurnOptions`

Decorators: `dataclass(frozen=True)`

- **`plugin_id`** = `str | None`
- **`app_id`** = `str | None`
- **`platform`** = `str | None`
- **`headers`** = `Mapping[str, str]`
- **`app_store`** = `Any`
- **`app_lease`** = `str | None`
- **`request`** = `Any`

## class `MobileReplySink`

### `response(self, stream, *, media_type)`

## class `_LeasedReplySink` *(internal)*

### `__init__(self, delegate, store, uid, token)`

### `release_after_interruption(self)`

### `response(self, stream, *, media_type)`

## Functions

### `record_chat_quota_question_best_effort(uid: str, *, idempotency_key: str, source: str, message_id: Optional[str] = None, chat_session_id: Optional[str] = None, platform: Optional[str] = None) -> None`

Best-effort counter write for paths where the billable work already happened
(e.g. voice stream after a visible ``message:`` frame).

### `run_chat_turn(uid, surface, session, message, reply_sink, *, principal, options = None)`

## Internal functions

### `_mobile_chat_stream_succeeded(frame: str) -> bool`

A mobile answer succeeds only at a terminal frame with renderable text.

### `_mobile_chat_stream_failed(frame: str) -> bool`

Typed in-band errors are failures even when a fallback done frame follows.

### `_build_quota_exceeded_reply(uid: str, data: SendMessageRequest, compat_app_id: Optional[str], detail: dict, chat_session: Optional[ChatSession] = None) -> ResponseMessage`

Persist the user's question + a canned AI reply and return it.

Both messages join `chat_session` when the request named one. Without it the
turn is stored unthreaded: the client shows it optimistically against the
session the user is looking at, and then it disappears on the next history
load, because that read is scoped to the session and these rows belong to no
session at all.

Mobile clients render the reply as a normal AI message, so users on
older builds without structured 402 handling at least see *why* nothing
happened instead of a silent failure. Desktop never reaches this path —
its client-side quota pre-check in AgentBridge throws BridgeError.quotaExceeded
before the request fires.

### `_build_quota_accounting_unavailable_reply(compat_app_id: Optional[str]) -> ResponseMessage`

SSE-visible retry copy when Free-plan counter persistence fails.

Returned as an in-memory ``done:`` frame only — do not persist a human or AI
message here. Persisting before accounting succeeds would orphan user text on
retries (fresh message ids / idempotency keys under the same outage).

### `_record_chat_quota_question(uid: str, *, idempotency_key: str, source: str, message_id: Optional[str] = None, chat_session_id: Optional[str] = None, platform: Optional[str] = None) -> None`

Persist the free-plan question counter. Callers that are about to invoke a
billable provider must treat failures as request failures (fail-closed).

### `async _release_chat_quota_question_best_effort(uid: str, *, idempotency_key: str) -> None`

Best-effort release for a question charged up front when the turn fails
terminally (provider error, empty answer) — the user keeps the question.
A release failure must never mask the original stream failure, and a retry
is idempotent on the same event doc.

### `_required_chat_quota_provider() -> str | None`

### `_run_chat_turn(uid, surface, session, message, reply_sink, *, principal, options = None)`

Shared turn preparation, quota, persistence and SSE producer; no Request required.

Synchronous preparation must run on db_executor for background async callers.
The returned iterator must be consumed inside the caller's surface lease.

### `_persist_message(uid, document)`

### `_assert_target_surface(surface, session, runtime)`

### `_acquire_app_turn(uid, sleep = time.sleep)`
