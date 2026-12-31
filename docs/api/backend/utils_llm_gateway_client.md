# `utils.llm.gateway_client`

<small>`utils/llm/gateway_client.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/gateway_client.py)</small>

**`LLM_GATEWAY_SERVICE_TOKEN_ENV_VAR`** = `'OMI_LLM_GATEWAY_SERVICE_TOKEN'`

**`LEGACY_LLM_GATEWAY_SERVICE_TOKEN_ENV_VAR`** = `'LLM_GATEWAY_SERVICE_TOKEN'`

**`LLM_GATEWAY_URL_ENV_VAR`** = `'OMI_LLM_GATEWAY_URL'`

**`DEFAULT_LLM_GATEWAY_URL`** = `'http://127.0.0.1:9080'`

**`LLM_GATEWAY_AUTO_LANE_PREFIX`** = `'omi:auto:'`

**`CHAT_STRUCTURED_AUTO_LANE_ID`** = `'omi:auto:chat-structured'`

**`CHAT_AGENT_AUTO_LANE_ID`** = `'omi:auto:chat-agent'`

**`PUBLIC_SHARED_CONVERSATION_CHAT_FEATURE`** = `'public_shared_conversation_chat'`

**`PUBLIC_SHARED_CONVERSATION_CHAT_AUTO_LANE_ID`** = `'omi:auto:public-shared-conversation-chat'`

**`LLM_GATEWAY_FEATURE_MODE_ENV_VAR`** = `'OMI_LLM_GATEWAY_FEATURE_MODE'`

**`LLM_GATEWAY_ALLOW_PROD_FEATURE_MODE_ENV_VAR`** = `'OMI_LLM_GATEWAY_ALLOW_PROD_FEATURE_MODE'`

**`LLM_GATEWAY_ALLOW_DIRECT_EXCEPTION_ENV_VAR`** = `'OMI_LLM_GATEWAY_ALLOW_DIRECT_MODEL_EXCEPTION'`

**`LLM_CHAT_AGENT_ROUTE_ENV_VAR`** = `'OMI_LLM_CHAT_AGENT_ROUTE'`

**`CHAT_AGENT_ROUTE_DIRECT`** = `'direct'`

**`CHAT_AGENT_ROUTE_GATEWAY`** = `'gateway'`

**`_CHAT_AGENT_ROUTE_DIRECT_VALUES`** = `frozenset({'direct', 'off', '0', 'false', 'no'})`

**`_CHAT_AGENT_ROUTE_GATEWAY_VALUES`** = `frozenset({'gateway', '1', 'true', 'yes', 'luna', 'on'})`

**`LLM_GATEWAY_CALLER`** = `'backend'`

**`LLM_GATEWAY_USER_UID_HEADER`** = `'X-Omi-User-Uid'`

**`LLM_GATEWAY_USAGE_FEATURE_HEADER`** = `'X-Omi-LLM-Feature'`

**`LLM_GATEWAY_APP_PLATFORM_HEADER`** = `'X-Omi-App-Platform'`

**`LLM_GATEWAY_APP_PLATFORMS`** = `frozenset({'desktop', 'mobile', 'web'})`

**`CHAT_EXTRACTION_TIMEOUT_SECONDS`** = `10.0`

**`BACKGROUND_CHAT_EXTRACTION_TIMEOUT_SECONDS`** = `35.0`

**`GATEWAY_TRANSPORT_STATUS_CODES`** = `frozenset({502, 504})`

**`_BYOK_GATEWAY_HEADER_PREFIX`** = `'X-Omi-Byok-'`

**`_BYOK_GATEWAY_HEADER_SUFFIX`** = `'-Key'`

**`FILE_CHAT_VISION_FEATURE`** = `'file_chat_vision'`

**`FILE_CHAT_DOCUMENTS_FEATURE`** = `'file_chat_documents'`

**`FILE_CHAT_VISION_AUTO_LANE_ID`** = `feature_auto_lane_id(FILE_CHAT_VISION_FEATURE)`

**`FILE_CHAT_DOCUMENTS_AUTO_LANE_ID`** = `feature_auto_lane_id(FILE_CHAT_DOCUMENTS_FEATURE)`

**`OPENAI_EMBEDDINGS_AUTO_LANE_ID`** = `'omi:auto:openai-embeddings'`

**`GEMINI_EMBEDDINGS_AUTO_LANE_ID`** = `'omi:auto:gemini-embeddings'`

**`EMBEDDINGS_TIMEOUT_SECONDS`** = `30.0`

**`_OPENAI_EMBEDDING_MAX_INPUT_TOKENS`** = `8191`

**`_OPENAI_EMBEDDING_MAX_BATCH_TOKENS`** = `300000`

**`_OPENAI_EMBEDDING_MAX_BATCH_ITEMS`** = `2048`

**`_FILE_CHAT_GATEWAY_TIMEOUT_SECONDS`** = `120.0`


## class `PublicSharedConversationChatGatewayUnavailable(Exception)`

The gateway-only public shared-chat lane could not produce an answer.

## class `GatewayDirectModelSurfaceBlocked(RuntimeError)`

A direct-provider LLM surface ran while feature mode requires the gateway.

Callers should treat this as a typed, user-safe failure for that surface — not as an
unexpected crash that falls through to the generic chat canned reply.

### `__init__(self, surface: str) -> None`

## class `GatewayContextChatOpenAI(ChatOpenAI)`

A shared client that adds user attribution at invocation time.

- **`_omi_gateway_feature`** = `str | None`

### `__init__(self, *args: Any, omi_gateway_feature: str | None = None, **kwargs: Any) -> None`

**Internal methods**

### `_convert_chunk_to_generation_chunk(self, chunk, default_chunk_class, base_generation_info)`

### `_get_request_payload(self, input_: Any, *, stop: list[str] | None = None, **kwargs: Any) -> dict`

## Functions

### `byok_gateway_header_name(provider: str) -> str`

Envelope header that forwards a user's BYOK key to the gateway.

### `is_gateway_transport_status_code(status_code: object) -> bool`

### `is_gateway_route_absent(error: object) -> bool`

Whether a gateway failure means the deployed gateway has no such route.

A gateway older than its caller answers an unknown path with Starlette's
bare ``{"detail": "Not Found"}``. A gateway that owns the route answers a
real rejection with an OpenAI-shaped ``{"error": {...}}`` body -- and
``model_not_found`` is also a 404. So the *body*, not the status, is what
separates "server predates client" from "server rejected this request";
treating every 404 as route-absence would silently swallow lane
misconfiguration.

### `is_gateway_model_not_found(error: object) -> bool`

Whether an OpenAI-compatible gateway rejected an unknown lane id.

The OpenAI SDK exposes the gateway's ``error.code`` as ``error.code``;
direct-provider file 404s have the same HTTP status but no
``model_not_found`` code. Keep that distinction closed so deploy skew can
degrade without misclassifying a genuinely deleted attachment.

### `get_llm_gateway_base_url() -> str`

### `get_llm_gateway_service_token() -> str | None`

### `is_auto_lane_id(model_or_lane: object) -> bool`

### `feature_auto_lane_id(feature: str) -> str`

### `should_route_features_through_gateway() -> bool`

### `should_route_company_paid_features_through_gateway() -> bool`

Company-paid generation is gateway-only; the rollout flag is no longer a fallback.

Keep ``should_route_features_through_gateway`` for compatibility surfaces
that still have an explicit migration state. Core ``get_llm`` callers use
this invariant so an unset flag or gateway outage can never send paid
requests directly to a provider.

### `get_chat_agent_route() -> str`

Return the effective agentic-chat route: ``direct`` or ``gateway``.

Explicit ``OMI_LLM_CHAT_AGENT_ROUTE`` wins. When unset, inherit the global
feature-mode switch so existing deployments keep prior behavior.

### `should_route_chat_agent_through_gateway() -> bool`

Whether managed agentic chat should use the gateway OpenAI-compatible lane.

Requires both the chat-agent route pin and global feature mode. This keeps
``OMI_LLM_CHAT_AGENT_ROUTE=direct`` safe while ``FEATURE_MODE=gateway`` for
other features (the 2026-08 chat outage footgun class).

### `raise_if_gateway_feature_mode_blocks_direct_model_surface(surface: str) -> None`

### `invoke_chat_structured_gateway(prompt: str, output_model: type[StructuredOutput], *, feature: str, timeout_seconds: float = CHAT_EXTRACTION_TIMEOUT_SECONDS) -> StructuredOutput | None`

Call the LLM gateway for chat structured extraction (pilot).

This is a **synchronous** function intended to be called only from sync
``def`` call sites (e.g. ``requires_context``). When such a sync function
is invoked by FastAPI it runs inside a threadpool, so the blocking HTTP
call does not stall the event loop. Do **not** call this from ``async def``
code without first offloading via ``run_blocking(llm_executor, ...)``.

### `async invoke_public_shared_conversation_chat_gateway(messages: list[dict[str, str]]) -> str`

Invoke the dedicated non-streaming public shared-conversation lane.

This surface is deliberately gateway-only. Every transport, status, or
response-shape fault becomes a typed unavailable result for the public API;
it never constructs or invokes a direct provider client.

### `record_chat_extraction_gateway_result(*, feature: str, outcome: str, reason: str, mode: str | None = None) -> None`

### `llm_gateway_headers(*, feature: str | None = None, platform: str | None = None) -> dict[str, str]`

Gateway headers for one request.

``platform`` is the client app platform when the caller knows it. It is
normalized to ``LLM_GATEWAY_APP_PLATFORMS``; an absent or unrecognized value
sends no header at all, so the attempt stays unattributed rather than guessed.

### `generate_image_via_gateway(*, model: str, prompt: str, size: str, quality: str, n: int, timeout_seconds: float = 120.0) -> Mapping[str, object]`

Call the gateway-owned image generation surface.

### `file_chat_auto_lane_id(*, pdf: bool) -> str`

The gateway file-chat lane for a request: PDFs take the file-part lane.

### `get_file_chat_gateway_async_client() -> AsyncOpenAI`

Async OpenAI SDK client pointed at the gateway's chat-completions surface.

The gateway is OpenAI-compatible, so file chat keeps its SDK streaming and
typed-error handling (``openai.NotFoundError`` / ``BadRequestError`` map to
the gateway's OpenAI-shaped error bodies) while the model call lands in the
gateway ledger.

### `get_file_chat_gateway_sync_client() -> OpenAI`

Sync counterpart of :func:`get_file_chat_gateway_async_client`.

### `file_chat_feature_header(lane_id: str, *, uid: str | None = None) -> dict[str, str]`

Per-request file-chat headers: feature plus the user the spend belongs to.

The cached SDK client only carries service auth. Attribution has to go on
the request or the gateway ledger row is unattributed.

### `invoke_openai_embeddings_gateway(texts: list[str], *, timeout_seconds: float = EMBEDDINGS_TIMEOUT_SECONDS, byok_api_key: str | None = None) -> list[list[float]]`

Sync OpenAI text-embedding-3-large hop through the gateway embeddings lane.

### `async ainvoke_openai_embeddings_gateway(texts: list[str], *, timeout_seconds: float = EMBEDDINGS_TIMEOUT_SECONDS, byok_api_key: str | None = None, isolated: bool = False) -> list[list[float]]`

Async counterpart of :func:`invoke_openai_embeddings_gateway`.

### `invoke_gemini_embedding_gateway(text: str, *, task_type: str, title: str | None = None, timeout_seconds: float = EMBEDDINGS_TIMEOUT_SECONDS) -> list[float]`

Sync Gemini embedding hop through the gateway (Vertex stays an upstream adapter).

### `async run_proactivity_gateway(*, uid: str, item_id: str, producer: str, call_id: str, step: str, request: dict[str, Any]) -> dict[str, Any]`

One authenticated v2 call. No retries or direct-provider fallback.

## Internal functions

### `_as_json_dict(value: object) -> JsonDict | None`

### `_as_json_list(value: object) -> JsonList | None`

### `_is_local_or_dev_runtime() -> bool`

### `_gateway_headers(*, feature: str | None = None, platform: str | None = None) -> dict[str, str]`

### `_chat_structured_payload(prompt: str, output_model: type[BaseModel], *, feature: str) -> JsonDict`

### `_strict_model_json_schema(output_model: type[BaseModel]) -> JsonDict`

Generate a strict-compatible JSON Schema for OpenAI Structured Outputs.

OpenAI strict structured outputs require every object schema to disallow
additional properties and mark every declared property as required. Pydantic
emits defaults for optional/domain fields; strip those from provider schemas
and represent optional values through their nullable type instead.

### `_normalize_strict_schema(schema: JsonDict) -> None`

Recursively normalize a Pydantic JSON schema for strict provider output.

### `_inline_ref_siblings(schema: JsonDict) -> None`

Inline local ``$ref`` schemas that carry sibling metadata.

Pydantic emits enum fields as ``{"$ref": "#/$defs/Enum", "description": ...}``.
That is valid JSON Schema, but OpenAI strict structured outputs reject some
``$ref`` nodes with sibling keywords. Pure local refs are left intact because
nested object refs are accepted and keep large schemas compact.

### `_extract_choice_content(response_body: object) -> object`

### `_validate_output_model(output_model: type[StructuredOutput], decoded: Mapping[str, object]) -> StructuredOutput`

### `_gateway_timeout(timeout_seconds: float) -> httpx.Timeout`

Keep feature-specific total budgets while bounding the gateway connect/read hop.

### `_file_chat_gateway_default_headers() -> dict[str, str]`

### `_openai_embedding_encoding() -> Any`

`@lru_cache(maxsize=1)`

### `_fit_openai_embedding_text(text: str) -> tuple[str, int]`

Return a provider-accepted string and its token count.

Empty strings and NUL bytes are rejected by the embeddings gateway / OpenAI
with HTTP 400, which aborts the whole batch. A single space keeps positional
alignment with the caller's inputs. Over-long text is prefix-truncated to
the model context instead of failing the request.

### `_openai_embedding_batches(texts: list[str]) -> list[list[str]]`

Split embedding inputs into requests the gateway and OpenAI will accept.

### `_embedding_vectors(body: object) -> list[list[float]]`

### `_post_openai_embedding_batch(response: httpx.Response) -> list[list[float]]`

### `_gateway_usage_headers(*, feature: str | None, platform: str | None = None) -> dict[str, str]`

### `_gateway_feature_for_current_request(default: str | None) -> str | None`
