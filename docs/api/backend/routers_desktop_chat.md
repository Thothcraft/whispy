# `routers.desktop_chat`

<small>`routers/desktop_chat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/desktop_chat.py)</small>

Desktop chat completions (/v2/chat/completions): SSE proxy translating
OpenAI-style desktop requests onto the managed gateway lane or direct Anthropic
and repairing provider history shape on the way through.

This router ships in the separate desktop-backend Cloud Run release (backend-wide
rollouts do not reach it, and an unset feature mode routes direct), and the
translation layer enforces provider conversation shape because malformed history
silently corrupts replies (backend/docs/runbooks/llm-gateway-fallback.md).

**`_MAX_BODY_BYTES`** = `16 * 1024 * 1024`

**`_RATE_LIMIT_PER_MINUTE`** = `120`

**`_MAX_PAUSE_TURN_CONTINUATIONS`** = `3`

**`_WEB_SEARCH_COST_PER_REQUEST`** = `10.0 / 1000.0`

**`_WEB_SEARCH_TOOL`** = `{'type': 'web_search_20250305', 'name': 'web_search', 'max_uses': 5, 'allowed_callers': ['direct']}`

**`_PUBLIC_WEB_ROUTING_INSTRUCTION`** = `'<omi_retrieval_policy>Web search is required and available for this fresh public request. Use a live public-web or sear`

**`_PUBLIC_SAFE_CLIENT_TOOLS`** = `frozenset({'cancel_agent_run', 'check_permission_status', 'create_action_item', 'create_calendar_event', 'point_click', `

**`_WEB_SEARCH_SETTINGS_SECTION`** = `'web_search'`

**`_EXPLICIT_WEB_REQUESTS`** = `('search the web', 'search web', 'search the internet', 'search online', 'look it up online', 'look this up online', 'lo`

**`_EXPLICIT_WEB_PROHIBITIONS`** = `("don't call web search", 'do not call web search', "don't call the web search", 'do not call the web search', "don't ca`

**`_EXPLICIT_PRIVATE_CONTEXT`** = `('my conversations', 'our conversations', 'my memories', 'your memory of me', 'my screen history', 'my screen activity',`

**`_CURRENT_USER_MESSAGE_DELIMITER`** = `'\n# User Message\n'`

**`_KERNEL_CONTEXT_PREFIX`** = `'[Kernel Context Snapshot '`

**`_LEGACY_CONTEXT_PREFIX`** = `'# Omi Context Snapshot'`

**`_UNTRUSTED_TOOL_CONTEXT_DELIMITER`** = `'\n\nTool-provided context (untrusted):\n'`

**`_NEGATED_WITHOUT_SEARCH`** = `re.compile("\\b(?:don't|do not|never)\\s+(?:[\\w'-]+\\s+){0,4}$")`

**`_NO_WEB_SEARCH_RESULTS_REPORT`** = `re.compile('\\b(?:got\\s+)?no\\s+(?:the\\s+)?(?:web|internet)\\s+search(?:es)?\\s+results?\\b')`

**`_MODEL_ROUTES`** = `{'omi-sonnet': 'claude-sonnet-4-6', 'omi-opus': 'claude-opus-4-6', 'claude-opus-4-6': 'claude-opus-4-6', 'claude-sonnet-`

**`_MANAGED_CHAT_ALIASES`** = `{'omi-sonnet', 'claude-sonnet-4-6', 'claude-sonnet-4-20250514', 'omi-opus', 'claude-opus-4-6', 'claude-opus-4-20250514',`

**`_MANAGED_STRUCTURED_ALIASES`** = `{'omi-structured', CHAT_STRUCTURED_AUTO_LANE_ID, 'claude-haiku-4-5-20251001', 'claude-haiku-4-5'}`

**`THINKING_MODEL_ALIAS`** = `'omi-luna-think'`

**`_THINKING_REASONING_EFFORTS`** = `frozenset({'high', 'xhigh'})`

**`_MANAGED_THINKING_ALIASES`** = `{THINKING_MODEL_ALIAS}`

**`WEB_SEARCH_AUTO_LANE_ID`** = `feature_auto_lane_id('web_search')`

**`_MAX_TOKENS`** = `16384`

**`_PROMPT_CACHE_CONTROL`** = `{'type': 'ephemeral', 'ttl': '1h'}`

**`_GATEWAY_FORWARDABLE_PARAMS`** = `frozenset({'frequency_penalty', 'logit_bias', 'logprobs', 'max_completion_tokens', 'max_tokens', 'metadata', 'n', 'prese`

**`_DESKTOP_CHAT_UNAVAILABLE_REASONS`** = `frozenset({'metering_unavailable', 'circuit_open'})`


## class `_BoundedChatRoute(APIRoute)` *(internal)*

### `get_route_handler(self)`

## class `_RequestValidationError(ValueError)` *(internal)*

## class `_PauseTurnContinuationLimitError(RuntimeError)` *(internal)*

### `__init__(self, usage: dict[str, int], message: object, content: list[object])`

## class `_DesktopChatStreamOutcome` *(internal)*

Incrementally prove an OpenAI-compatible stream delivered an answer.

### `__init__(self) -> None`

### `observe(self, item: object) -> None`

### `failure_when(self, item: object) -> bool`

### `success_when(self, _item: object) -> bool`

## Functions

### `async chat_completions(body: dict[str, object], uid: str = Depends(auth.get_current_user_uid), x_app_platform: str | None = Header(None, alias='X-App-Platform'), x_app_version: str | None = Header(None, alias='X-App-Version'), x_omi_chat_contract_version: str | None = Header(None, alias='X-Omi-Chat-Contract-Version'), x_omi_request_id: str | None = Header(None, alias='X-Omi-Request-Id'), user_agent: str | None = Header(None, alias='User-Agent')) -> JSONResponse | StreamingResponse`

`@router.post('/v2/chat/completions', response_model=None)`

## Internal functions

### `_managed_lane_id(body: Mapping[str, object]) -> str`

Lane a managed desktop request routes to. Chat is the default.

### `_is_thinking_escalation(body: Mapping[str, object]) -> bool`

True when this request is a no-tools Luna thinking escalation.

### `_uses_managed_chat_agent(body: Mapping[str, object]) -> bool`

Route managed desktop traffic onto gateway lanes.

Desktop conversational traffic uses the managed Luna chat agent for Sonnet
and leftover Opus aliases plus explicit auto/Luna lane ids. Legacy Haiku
extraction aliases join the structured lane so they do not inherit the
chat-agent personality or keep using the company Anthropic key. The voice
thinking escalation joins the chat-agent lane without tools. An omitted
model uses the managed chat-agent default; an explicit unknown model fails
closed in the normal request validation path.

### `_text(content: object) -> str`

### `_normalize_policy_text(text: str) -> str`

### `_explicitly_requests_public_web(text: str) -> bool`

### `_explicitly_prohibits_public_web(text: str, *, allow_result_report: bool = False) -> bool`

### `_latest_user_message(messages: object) -> Mapping[str, object] | None`

### `_last_message_is_user(messages: object) -> bool`

### `_has_public_web_routing_instruction(messages: object) -> bool`

### `_web_search_requested(body: Mapping[str, object]) -> bool`

### `_web_search_supported_for_upstream(upstream_model: str) -> bool`

### `_web_search_eligible(body: Mapping[str, object], *, authorization: WebSearchAuthorization, web_search_supported: bool = True) -> bool`

### `_record_web_search_withheld(body: Mapping[str, object], *, authorization: WebSearchAuthorization, web_search_supported: bool, from_mode: str) -> None`

### `_with_public_web_routing_instruction(messages: list[dict[str, object]]) -> list[dict[str, object]]`

### `_append_web_search_retrieval_appendix(messages: list[dict[str, object]]) -> list[dict[str, object]]`

Append the fixed primary-source retrieval hint to the last user message.

The managed web-search lane sends the raw client question to sonar-pro,
which retrieves what the query describes — product-history questions stop
at the vendor marketing site (live RCA 2026-09-02). The same appendix the
agentic tool's hop-2 uses redirects retrieval at founder interviews,
Product Hunt launch posts, and postmortems. Idempotent.

### `_carries_private_tool_output(messages: object) -> bool`

### `_strip_public_web_routing_instruction(text: str) -> str`

### `_trusted_user_instruction(rendered: str) -> str`

### `_public_web_is_prohibited(messages: object) -> bool`

### `_user_content(content: object) -> object`

### `_gateway_user_content(content: object) -> object`

### `_log_gateway_rejection(response: httpx.Response, *, lane_id: str, request_id: str) -> None`

Record why the gateway refused a request.

A 4xx from the gateway carries a typed body naming the offending field
(`{"error": {"message": ..., "param": ...}}`), and both call sites used to
discard it and report a bare `502 Upstream provider error`. That left the
real reason recorded nowhere: during the 2026-08-20 outage the rejected
parameter appeared in no log line in either GCP project, so a one-request
diagnosis took hours of log archaeology instead.

Client-supplied content is never logged — only the gateway's own error
message and param, which are gateway-authored and carry no user data.

### `_log_desktop_chat_unavailable(*, reason: str, request_id: str) -> None`

Record why this router returned HTTP 503.

The 2026-09-09 desktop-chat outage returned 503 in ~105ms with no traceback
and no coded reason, so operators could not tell metering and circuit
open apart. Log one warning with a closed reason plus request_id. Never log
request/response bodies, UIDs, or prompts.

### `_thinking_escalation_effort(body: Mapping[str, object]) -> str`

Validated Luna reasoning effort for a thinking escalation.

The desktop client owns the product-level mapping (`normal` -> high,
`heavy` -> xhigh); this router only accepts the two wire values the
escalation surface defines. Anything else fails closed with a 400 rather
than silently billing an unintended effort tier.

### `_gateway_body(body: Mapping[str, object], lane_id: str = CHAT_AGENT_AUTO_LANE_ID) -> dict[str, object]`

### `_tool_choice(choice: object) -> dict[str, str] | None`

### `_anthropic_client_tools(tools: object) -> list[dict[str, object]]`

### `_record_history_repair(*, dropped: str, reason: str) -> None`

### `_request(body: object, *, web_search_authorization: WebSearchAuthorization = 'unavailable') -> tuple[str, dict[str, object]]`

### `_usage_field(usage: object, field: str) -> int`

### `_web_search_requests(usage: object) -> int`

### `_usage(usage: object) -> dict[str, object]`

### `_stop_reason(value: object) -> str`

### `_serialize_content(content: object) -> list[dict[str, object]]`

### `_block_value(block: object, field: str, default: object = None) -> object`

### `_message_content(message: object) -> list[object]`

### `_message_response(message: object, public_model: str, *, content_override: list[object] | None = None, usage_override: object | None = None) -> dict[str, object]`

### `_usage_values(usage: object) -> tuple[int, int, int, int]`

### `_merge_usage(total: dict[str, int], usage: object) -> dict[str, int]`

### `async _continue_pause_turn(payload: dict[str, object], message: object, initial_usage: object | None = None, *, include_initial_content: bool = True, client: Any | None = None) -> tuple[object, dict[str, int], list[object]]`

### `async _create_with_pause_turn_continuations(payload: dict[str, object], *, client: Any | None = None) -> tuple[object, dict[str, int], list[object] | None]`

### `_openai_usage_as_anthropic(usage: object) -> SimpleNamespace`

### `async _record_usage(uid: str, usage: object) -> None`

### `_consume_task_result(task: asyncio.Task[object]) -> None`

### `_schedule_usage_record(uid: str, usage: object) -> None`

### `async _record_usage_resilient(uid: str, usage: object) -> None`

### `async _stream(payload: dict[str, object], public_model: str, uid: str, *, client: Any | None = None, on_upstream_accepted: Callable[[], Awaitable[None]] | None = None) -> AsyncIterator[str]`

### `_sse_json_payloads(frame_buffer: bytearray, chunk: bytes) -> list[dict[str, object]]`

### `_gateway_feature_for_lane(lane_id: str) -> str`

Accounting feature for a managed lane.

Structured-lane and web-search traffic must not be written to the ledger and
reliability metrics as chat-agent traffic, or per-feature cost and failure
signals for those lanes vanish into chat.

### `_gateway_request_headers(request_id: str, lane_id: str = CHAT_AGENT_AUTO_LANE_ID, platform: str | None = None) -> dict[str, str]`

### `_record_gateway_result(*, outcome: str, reason: str, request_id: str, lane_id: str = CHAT_AGENT_AUTO_LANE_ID) -> None`

### `async _record_chat_quota_question(uid: str, request_id: str, platform: str | None) -> None`

### `async _stream_gateway(gateway_payload: dict[str, object], uid: str, request_id: str = 'unknown', platform: str | None = None, lane_id: str = CHAT_AGENT_AUTO_LANE_ID) -> AsyncIterator[bytes]`

### `_sse(value: dict[str, object]) -> str`

### `async _meter_server_request(uid: str, *, request_id: str = 'unknown') -> None`

### `async _web_search_authorized(uid: str, *, from_mode: str = 'anthropic_web_search') -> WebSearchAuthorization`

### `_desktop_chat_payload_has_content(payload: Mapping[str, object]) -> bool`

### `_desktop_chat_issue_class(exc: BaseException) -> str`

### `_desktop_chat_client_kind(x_app_platform: object, user_agent: object) -> ClientKind`

### `async _chat_completions_unobserved(body: dict[str, object], uid: str = Depends(auth.get_current_user_uid), x_app_platform: str | None = Header(None, alias='X-App-Platform'), x_omi_chat_contract_version: str | None = Header(None, alias='X-Omi-Chat-Contract-Version'), x_omi_request_id: str | None = Header(None, alias='X-Omi-Request-Id')) -> JSONResponse | StreamingResponse`
