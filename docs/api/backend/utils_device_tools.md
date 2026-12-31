# `utils.device_tools`

<small>`utils/device_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/device_tools.py)</small>

Client-executed device tools.

Some capabilities only exist on the user's own device. iOS can present a message
compose sheet but has no API for sending silently, and only the phone can read
its own Contacts store. Those tools cannot run on the server, so the model calls
them like any other tool and the backend round-trips the call to the client that
opened this chat stream.

Transport, deliberately reusing what already exists:

1. The tool coroutine announces the call on the SSE stream that is *already open*
   for this turn, as a ``tool:`` frame. No suspend/resume of the streaming
   generator is required — the turn simply stays open while the user decides.
2. The client executes it locally and POSTs the result to
   ``/v2/messages/device-tool/{call_id}/result``.
3. That handler writes the result to Redis; the awaiting coroutine polls for it.

Polling rather than pub/sub is what makes this correct under multiple workers:
the POST may land on a different worker than the one holding the awaiting
coroutine, and a poll on a shared key does not care which worker wrote it. The
latency floor is a human tapping a compose sheet, so a 250ms poll is far below
the noise.

**`DEVICE_TOOL_POLL_INTERVAL_SECONDS`** = `0.25`

**`DEVICE_TOOL_STREAM_HEADROOM_SECONDS`** = `30`

**`DEVICE_TOOL_MIN_TIMEOUT_SECONDS`** = `15`

**`DEVICE_TOOL_RESULT_TTL_SECONDS`** = `600`

**`DEVICE_TOOL_NAMES`** = `frozenset(DEVICE_TOOL_SPECS)`

**`MAX_DEVICE_TOOL_RESULT_BYTES`** = `64 * 1024`

**`_STORE_DEVICE_TOOL_RESULT_SCRIPT`** = `"\nif redis.call('EXISTS', KEYS[1]) == 0 then\n  return 0\nend\nredis.call('SETEX', KEYS[2], ARGV[1], ARGV[2])\nredis.ca`


## class `ProposeMessageInput(BaseModel)`

- **`to`** = `list[str]`
- **`text`** = `str`
- **`subject`** = `Optional[str]`

## class `SearchContactsInput(BaseModel)`

- **`query`** = `str`
- **`limit`** = `Optional[int]`

## class `PermissionRequestInput(BaseModel)`

- **`type`** = `str`

## class `UnknownDeviceToolCall(Exception)`

Raised when a result arrives for a call that is not in flight.

## Functions

### `device_tool_timeout_for_stream_budget(stream_budget_seconds: float) -> int`

The longest wait that still lets the tool time out before the turn does.

### `device_tool_result_key(uid: str, call_id: str) -> str`

### `device_tool_inflight_key(uid: str, call_id: str) -> str`

### `mark_device_tool_inflight(uid: str, call_id: str) -> None`

Record that this uid is genuinely waiting on this call.

Without a marker the result endpoint is a write primitive: any authenticated
caller could invent call ids and park a value in shared Redis for each one.
The marker is what makes an accepted write mean "you were asked for this".

### `claim_device_tool_inflight(uid: str, call_id: str) -> bool`

Consume the in-flight marker, returning whether this call was expected.

DELETE reports how many keys it removed, so the check and the consume are one
atomic operation: two racing submissions cannot both be accepted.

### `clear_device_tool_inflight(uid: str, call_id: str) -> None`

### `store_device_tool_result(uid: str, call_id: str, payload: dict) -> None`

Record a client's result for an in-flight device tool call.

Raises ``UnknownDeviceToolCall`` when nothing was waiting for this call id,
and ``ValueError`` when the payload is larger than a result can legitimately
be — both before anything is written.

### `build_device_tools(uid: str, available_tool_names: set[str], callback: Any, timeout_seconds: int | Callable[[], int]) -> list`

Build LangChain tools for the device capabilities this client declared.

``available_tool_names`` comes from the client on the request that opened
this turn. A tool the client did not declare is never advertised, so the
model cannot call a capability the device in hand does not have — an iPad
with no messaging service, or an Android build with no implementation.

``timeout_seconds`` has no default on purpose. Only the caller knows the
turn's stream budget, and a wait that outlives it silently converts a
user-cancelled sheet into a dead turn; requiring it makes the caller state
the bound rather than inherit a stale one.

## Internal functions

### `_read_device_tool_result(uid: str, call_id: str) -> Optional[dict]`

### `_clear_device_tool_result(uid: str, call_id: str) -> None`

### `async _await_device_tool_result(uid: str, call_id: str, timeout_seconds: int) -> dict`

Poll for the client's result until it arrives or the bound elapses.

### `_build_one(uid: str, name: str, spec: dict, callback: Any, timeout_seconds: int | Callable[[], int])`
