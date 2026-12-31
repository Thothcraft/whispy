# `utils.mcp_analytics`

<small>`utils/mcp_analytics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_analytics.py)</small>

Privacy-safe product telemetry for hosted MCP tool calls and requests.

``MCP Tool Call`` is the stable PostHog event contract for the hosted
Streamable HTTP MCP tool boundary, and ``MCP Active`` is the once-per-uid/client-
per-day transport-presence diagnostic. ``MCP Tool Use Succeeded`` is the
unsampled per-call success stream for dashboard qualification. The per-POST
envelope is NOT a PostHog event: it is a structured ``mcp_request`` log line emitted for 100%
of requests so log-based metrics carry the volume PostHog pricing cannot.

PostHog properties deliberately contain only closed enums and bounded
numeric values. In particular, they never contain tool arguments, result
content, OAuth/API-key credentials, user identifiers, client IDs, IP
addresses, user agents, or exception text.

**`MCP_TOOL_CALL`** = `'MCP Tool Call'`

**`MCP_ACTIVE`** = `'MCP Active'`

**`MCP_ANONYMOUS_DISTINCT_ID`** = `'mcp-anonymous'`

**`MCP_REQUEST_LOG_MESSAGE`** = `'mcp_request'`

**`MCP_TOOL_CALL_USER_SAMPLE_RATE_ENV`** = `'MCP_TOOL_CALL_USER_SAMPLE_RATE'`

**`MCP_TOOL_CALL_USER_SAMPLE_RATE_DEFAULT`** = `0.25`

**`MCP_TOOL_CALL_USER_SAMPLE_SALT`** = `'omi:mcp-tool-call:user-sample:v1:'`

**`MCP_ACTIVE_REDIS_PREFIX`** = `'mcp:active'`

**`MCP_ACTIVE_TTL_SECONDS`** = `172800`

**`MCP_ACTIVE_LOCAL_SEEN_MAX`** = `100000`

**`_CHATGPT_CLIENT_IDS`** = `frozenset((client_id for client_id in {'omi-chatgpt-prod', 'omi-chatgpt-dev', os.getenv('MCP_OAUTH_CHATGPT_CLIENT_ID', '`

**`_CLAUDE_CLIENT_IDS`** = `frozenset((client_id for client_id in {'omi-claude-prod', os.getenv('MCP_OAUTH_CLAUDE_CLIENT_ID', '')} if client_id))`

**`_TOOL_OPERATIONS`** = `{spec.name: spec.operation for spec in TOOL_SPECS}`

**`_KNOWN_TOOLS`** = `frozenset((spec.name for spec in TOOL_SPECS))`

**`_WRITE_OPERATIONS`** = `frozenset({spec.write_operation for spec in TOOL_SPECS} | {'other'})`

**`_RESULT_LIST_KEY_BY_TOOL`** = `{'get_memories': 'memories', 'search_memories': 'memories', 'create_memories': 'results', 'get_conversations': 'conversa`

**`_MCP_CLIENT_NAMES`** = `frozenset({'claude_code', 'claude_ai', 'claude_desktop', 'cursor', 'codex', 'chatgpt', 'grok_cli', 'python_sdk', 'node_s`

**`_MCP_METHODS`** = `frozenset({'initialize', 'notifications/initialized', 'tools/list', 'tools/call', 'ping', 'server/discover', 'subscripti`

**`_MCP_ERROR_CODES`** = `frozenset({'none', 'not_found', 'paid_plan_required', 'invalid_arguments', 'authorization_denied', 'rate_limited', 'unav`

**`MCP_QUALIFYING_INITIATORS`** = `frozenset({'user', 'unknown'})`

**`MCP_QUALIFYING_CALLS_PER_UTC_DAY`** = `2`

**`MCP_TOOL_USE_SUCCEEDED`** = `'MCP Tool Use Succeeded'`

**`MCP_SUCCESS_SCHEMA_VERSION`** = `2`


## Functions

### `normalize_client_name(client_name: Any, user_agent: Any) -> str`

Normalize clientInfo.name/User-Agent into the closed client enum.

### `mcp_method_enum(method: Any) -> str`

### `mcp_tool_enum(tool_name: Any) -> str`

Tool names are allowlisted to the registry; anything else is ``unknown``.

### `mcp_protocol_version_enum(version: Any) -> str`

### `mcp_error_code_enum(error_code: Any) -> str`

### `tool_call_user_sample_rate() -> float`

### `user_in_tool_call_sample(uid: Any, rate: float) -> bool`

Deterministic per-uid sampling: a uid is either fully in or fully out.

The decision is a salted SHA256 bucket of the uid — identical on every
instance and deploy, with no per-event randomness — so a sampled user's
calls are ALL sent, keeping per-user journeys intact.

### `emit_mcp_posthog_event(distinct_id: Optional[str], event: str, properties: dict) -> bool`

### `log_mcp_request(*, jsonrpc_methods: List[str], message_count: int, is_handshake: bool, protocol_version: Any, client_name: Any, auth_type: Any, http_status: Any, path: Any, duration_ms: float, tool_name: Any = None) -> None`

Write the per-POST ``mcp_request`` envelope as one exact JSON object.

Emitted for 100% of POSTs — including auth and rate-limit failures — so
Cloud Logging ingests it as ``jsonPayload`` and log-based metrics can be
built on it. This is the only place these fields are emitted; there is no
``MCP Request`` PostHog event.

### `schedule_mcp_active(*, uid: Optional[str], client_name: Any, transport: Any, protocol_version: Any, first_tool: Any = None) -> None`

Queue the once-per-uid/client-per-day ``MCP Active`` marker without delaying the response.

### `emit_mcp_active(*, uid: str, client_name: Any, transport: Any, protocol_version: Any, first_tool: Any = None) -> None`

Emit the daily active marker; the NX claim caps it at one per uid/client per UTC day.

### `mcp_success_op_type(tool_name: str) -> str`

Collapse registry operations into the closed success-event dimension.

### `schedule_mcp_tool_use_succeeded(*, uid: str, tool_name: Any, client_name: Any, initiator: str = 'unknown') -> None`

Enqueue every application success directly onto the family's SDK queue.

No current transport signal verifies initiation; never infer it from OAuth,
arguments or client names. Keep scheduled_agent successes in the raw stream
for downstream qualification and cadence analysis. No sampling or Redis.

### `emit_mcp_tool_use_succeeded(*, uid: str, tool_name: Any, client_name: Any, initiator: str, occurred_at: datetime) -> None`

One unsampled event per success; SDK enqueue is bounded and non-blocking.

### `schedule_mcp_tool_call(*, uid: str, tool_name: object, auth_type: object, client_id: Optional[str], outcome: str, authorization_outcome: str, error_category: str, duration_ms: float, result_count: int, error_code: str = 'none', protocol_version: Any = 'unknown', client_name: Any = 'unknown', in_batch: bool = False, write_operation: Any = 'none') -> None`

Queue optional analytics without delaying or changing the MCP response.

### `emit_mcp_tool_call(*, uid: str, tool_name: object, auth_type: object, client_id: Optional[str], outcome: str, authorization_outcome: str, error_category: str, duration_ms: float, result_count: int, error_code: str = 'none', protocol_version: Any = 'unknown', client_name: Any = 'unknown', in_batch: bool = False, write_operation: Any = 'none', user_sample_rate: float = MCP_TOOL_CALL_USER_SAMPLE_RATE_DEFAULT) -> None`

Emit the shared PostHog event using only bounded, allowlisted values.

### `result_count_for_tool_result(tool_name: object, result: Mapping[str, Any]) -> int`

Return only a capped top-level result cardinality, never result contents.

### `error_category_for_code(code: int, *, authorization_denied: bool = False) -> str`

### `authorization_outcome_for_code(code: int, *, authorization_denied: bool = False) -> str`

### `mcp_client_family(auth_type: object, client_id: Optional[str]) -> str`

Bounded client family (chatgpt, claude, other_registered, api_key, unknown) for metric labels.

## Internal functions

### `_utc_day(now: Optional[datetime] = None) -> str`

### `_mcp_active_seen_reset_day(now: Optional[datetime] = None) -> str`

Return the current UTC day, clearing the local cache on rollover.

### `_mcp_active_locally_seen(uid: str, client_name: str, *, now: Optional[datetime] = None) -> bool`

### `_mcp_active_mark_local(uid: str, client_name: str, *, now: Optional[datetime] = None) -> None`

### `_sample_rate(env_name: str, default: float) -> float`

### `_bounded_sample_rate(value: Any, default: float) -> float`

Event property: sample rates are finite and bounded to [0, 1].

### `_active_client_enum(value: Any) -> str`

### `_claim_daily_active_marker(uid: str, client_name: str, *, now: Optional[datetime] = None) -> Optional[bool]`

Redis ``SET NX EX`` dedupe: True only for the first claim of the UTC day.

Returns ``None`` when Redis errored, so callers skip local caching and
keep retrying. Fail-open: a Redis error skips the marker event but never
blocks or fails the request it rode in on.

### `_normalize_tool(tool_name: object) -> str`

### `_normalize_operation(tool_name: object) -> str`

### `_normalize_client(auth_type: object, client_id: Optional[str]) -> str`

### `_normalize_transport(auth_type: object) -> str`

### `_bounded_int(value: object, *, maximum: int) -> int`
