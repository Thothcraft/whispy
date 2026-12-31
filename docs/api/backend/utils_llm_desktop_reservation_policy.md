# `utils.llm.desktop_reservation_policy`

<small>`utils/llm/desktop_reservation_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/desktop_reservation_policy.py)</small>

Desktop reservation admission; classify protocol shape, never prompt content.

**`POLICY_ACTIONS`** = `Counter('omi_vertex_reservation_policy_total', 'Reservation policy decisions', ['model', 'state', 'lane', 'action', 'bui`

**`TASK_TOOLS`** = `frozenset({'search_similar', 'search_keywords', 'no_task_found', 'extract_task', 'reject_task'})`

**`MIN_CAPABLE_BUILD_ENV`** = `'OMI_VERTEX_LEGACY_TASK_MIN_CAPABLE_MACOS_BUILD'`

**`MIN_TERMINAL_TOOL_BUILD`** = `7000`

**`_MACOS_AGENT`** = `re.compile('(?:Omi|Omi%20Beta)/([0-9]+) CFNetwork/[0-9.]+ Darwin/[0-9.]+')`


## Functions

### `positive_build(raw: str) -> int | None`

### `identified_macos_build(headers: Mapping[str, str]) -> int | None`

### `build_bucket(build: int | None) -> str`

### `desktop_lane(headers: Mapping[str, str], payload: object) -> str`

### `admission(model: str, state: State, lane: str, mode: str, *, bucket: str = 'unidentified') -> str`

### `refusal_body(*, streaming: bool) -> bytes`

### `luna_unsupported_shape(payload: Mapping[str, Any]) -> bool`

Reject Gemini-only media/tools instead of silently dropping their meaning.

The shipped screen extractor's JPEG + text + JSON schema is supported.
This is a wire-shape check, not a model quality or live-availability claim.

### `async should_refuse(model: str, action: str, body: bytes, headers: Mapping[str, str], *, byok: bool, refresh: Callable[[], Awaitable[dict[str, State]]]) -> bool`

### `refusal_response(*, streaming: bool, headers: Mapping[str, str]) -> Response`
