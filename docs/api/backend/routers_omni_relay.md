# `routers.omni_relay`

<small>`routers/omni_relay.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/omni_relay.py)</small>

**`GEMINI_URL`** = `'wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?ke`

**`OPENAI_URL`** = `'wss://api.openai.com/v1/realtime?model={model}'`

**`OPENAI_DEFAULT_MODEL`** = `DEFAULT_REALTIME_MODELS['openai']`

**`RELAY_RESPONSE_BUCKET`** = `'realtime_relay'`

**`RESPONSES_GRACE_PAST_CAP`** = `2`

**`MAX_OPEN_RELAY_SOCKETS_PER_USER`** = `2`


## Functions

### `async omni_relay(websocket: WebSocket)`

`@router.websocket('/v1/omni/relay')`

## Internal functions

### `_quota_exhausted(snapshot: dict) -> bool`

The one exhaustion predicate for the relay: hard-capped plans stop, overage plans keep going.

### `_relay_responses_allowed(snapshot: dict) -> int | None`

How many relay responses this month the plan allows, or ``None`` for overage plans.

### `_count_relay_response(uid: str) -> tuple[int, dict]`

Runs on the DB executor: persist one more relay response, then read the month and the quota fresh.

Resolving the customer client here keeps first-use credential parsing off
the event loop.

### `_admit_relay_socket(uid: str) -> bool`

### `_release_relay_socket(uid: str) -> None`

### `_relay_responses_this_month(uid: str) -> int`

Runs on the DB executor: the connect-time read of the persisted admission count.

### `_relay_turn_attempt(*, session_id: str, uid: str, provider: str, model: str, payer: str, ordinal: int, turn: RealtimeTurnUsage) -> ManagedAttempt`

The ledger row for one provider response observed on the relay.

Every turn of a session shares one invocation id and takes the next
ordinal, so a session's turns group in the ledger the way a gateway
request's retries do.

### `_upstream(provider: str, model: str | None) -> tuple[tuple[str, dict[str, str]], None] | tuple[None, str]`

Return (url, headers) for the chosen provider, or (None, reason).

Prefers the caller's BYOK key (so BYOK users pay their own way, same as the
rest of the API); falls back to the platform key for entitled non-BYOK users.

### `async _relay_entitled(websocket: WebSocket, uid: str, provider: str, validated_byok: dict[str, str]) -> None`

The relay past auth: quota admission, then the pumps.

### `async _relay_session(websocket: WebSocket, uid: str, provider: str, validated_byok: dict[str, str], *, capped: bool) -> None`

An admitted relay session: provider connection, the two pumps, accounting and quota enforcement.

``capped`` says whether this socket already holds one of the user's
per-process slots (Omi-paid on a hard-capped plan at connect). A session
that was not capped at connect enrolls the moment a fresh snapshot shows a
hard cap — a downgrade mid-session — so the per-replica bound holds then too.
