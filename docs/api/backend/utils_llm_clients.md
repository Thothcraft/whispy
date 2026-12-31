# `utils.llm.clients`

<small>`utils/llm/clients.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/clients.py)</small>

LLM client construction and re-export seam: Luna/OpenAI instances, the
desktop Anthropic path, and OpenRouter, with shared prompt-cache and usage
callback wiring.

The broad re-export surface (hence the noqa above) is deliberate -- feature
modules construct clients through here so provider routing, caching and usage
accounting stay one decision instead of per-feature copies
(backend/utils/llm/ARCHITECTURE.md).

**`_GEMINI_OPENAI_BASE_URL`** = `GEMINI_OPENAI_BASE_URL`

**`_BYOK_CACHE_MAX_SIZE`** = `256`

**`_BYOK_CACHE_TTL_SECONDS`** = `3600`

**`ANTHROPIC_AGENT_MODEL`** = `get_model('chat_agent')`

**`ANTHROPIC_AGENT_COMPLEX_MODEL`** = `get_model('chat_agent')`


## class `_LLMErrorCallback(BaseCallbackHandler)` *(internal)*

LangChain callback that tags provider errors with platform/BYOK source.

### `__init__(self, provider: str, model: str = '', feature: str = '')`

### `on_llm_error(self, error: BaseException, **kwargs) -> None`

## class `_AnthropicClientProxy` *(internal)*

Forwards every attribute to the appropriate anthropic.AsyncAnthropic for the request.

### `__init__(self, default: Optional[anthropic.AsyncAnthropic] = None)`

### `__getattr__(self, name: str)`

**Internal methods**

### `_default_client(self) -> anthropic.AsyncAnthropic`

### `_resolve(self) -> anthropic.AsyncAnthropic`

## class `_OpenAIEmbeddingsProxy` *(internal)*

Transparent proxy for OpenAIEmbeddings that uses BYOK OpenAI when set.

- **`_METHODS_TO_WRAP`** = `{'embed_documents', 'aembed_documents', 'embed_query', 'aembed_query'}`

### `__init__(self, model: str, default: Optional[OpenAIEmbeddings], ctor_kwargs: Dict[str, Any])`

### `embed_query(self, text: str) -> List[float]`

### `embed_documents(self, texts: List[str]) -> List[List[float]]`

### `async aembed_query(self, text: str) -> List[float]`

### `async aembed_documents(self, texts: List[str]) -> List[List[float]]`

### `__getattr__(self, name: str)`

**Internal methods**

### `_default_client(self) -> OpenAIEmbeddings`

### `_resolve(self) -> OpenAIEmbeddings`

### `_is_key_failure(e: Exception) -> bool`

`@staticmethod`

### `_gateway_mode(self) -> bool`

Whether embeddings hop the gateway ledger lane.

A misconfigured prod rollout raises RuntimeError; embeddings are
load-bearing for memory/vector search, so that degrades to the direct
kill-switch path instead of failing closed.

### `_is_gateway_key_failure(self, error: Exception) -> bool`

### `_reraise_unless_route_absent(self, error: Exception, operation: str) -> None`

Swallow only "this gateway has no embeddings route" so the caller
falls through to the direct path; re-raise everything else.

A gateway deployed before this backend 404s the route, and embeddings
are load-bearing for memory and vector search -- without this, that
skew fails every conversation finalization instead of costing us the
gateway ledger row. This is the same availability-over-accounting
trade ``_gateway_mode`` already makes for a misconfigured rollout,
applied to the one skew it could not see: a healthy gateway that is
simply older than its client.

### `_gateway_embed_texts(self, texts: List[str]) -> List[List[float]]`

### `async _agateway_embed_texts(self, texts: List[str]) -> List[List[float]]`

## class `_LazyClientProxy` *(internal)*

Resolve a compatibility client only when a caller first uses it.

### `__init__(self, factory: Callable[[], Any])`

### `__getattr__(self, name: str) -> Any`

### `__or__(self, other: Any) -> Any`

### `__ror__(self, other: Any) -> Any`

**Internal methods**

### `_resolve(self) -> Any`

## Functions

### `get_direct_anthropic_client(*, byok_api_key: str | None = None) -> anthropic.AsyncAnthropic`

Return Anthropic without consulting the feature gateway switch.

Desktop chat has a legacy Anthropic fallback for BYOK and specialist model
requests. Calling the module-level proxy there would re-enter the managed
gateway whenever the global feature flag is enabled.

### `get_openai_chat(model: str, **kwargs) -> ChatOpenAI`

Explicit factory; equivalent to using the module-level proxies.

### `get_llm(feature: str, streaming: bool = False, cache_key: Optional[str] = None, prompt_cache_options: Optional[dict[str, str]] = None, request_timeout: float | None = None, max_retries: int | None = None, *, uid: str | None = None) -> BaseChatModel`

Get the LLM client for a feature based on the active Model QoS profile.

Works for OpenAI, Gemini, OpenRouter, and other registered OpenAI-compatible
providers. Returns a BaseChatModel. For Anthropic/Perplexity, use
get_model(feature) to get the model string and the provider-specific client.

### `get_llm_gateway_chat_structured(streaming: bool = False, cache_key: Optional[str] = None, request_timeout: float | None = None) -> BaseChatModel`

Return the gateway chat-structured lane as a LangChain chat model.

Use this for shadow/eval comparisons that need the shared structured lane.
Company-paid live feature calls use ``get_llm(feature)`` and their own
mandatory feature lane.

### `get_qos_info() -> Dict[str, Dict[str, str]]`

Return full feature→(model, provider) mapping for the active profile (debugging/monitoring).

### `num_tokens_from_string(string: str) -> int`

Returns the number of tokens in a text string.

### `generate_embedding(content: str) -> List[float]`

### `gemini_embed_query(text: str) -> List[float]`

Embed a query using Gemini embedding-001 (3072-dim) for screen activity search.

Uses RETRIEVAL_QUERY task type to match the RETRIEVAL_DOCUMENT embeddings
generated by the desktop app.

Gateway feature mode hops the omi:auto:gemini-embeddings lane (Vertex stays
an upstream adapter) so the call lands in the spend ledger. A Gemini BYOK
key keeps the thin direct AI Studio path — the gateway Vertex adapter
fail-closes BYOK — and FEATURE_MODE=off keeps the legacy direct path.

## Internal functions

### `_anthropic_module()`

### `_chat_anthropic_cls()`

### `_chat_google_generative_ai_cls()`

### `__getattr__(name: str) -> object`

### `_fallback_get_gateway_anthropic_client(*, byok_api_key = None)`

### `_resolve_gateway_anthropic_client()`

### `_require_client_budget(feature: str, *, provider: str | None = None, allow_byok: bool = True, uid: str | None = None) -> None`

Last budget guard for every client factory, including new feature names.

### `_get_llm_error_callback(provider: str, model: str = '', feature: str = '') -> _LLMErrorCallback`

### `_with_llm_callbacks(kwargs: Dict[str, Any], provider: str, model: str = '', feature: str = '') -> Dict[str, Any]`

### `_warn_gateway_embeddings_route_absent(operation: str) -> None`

Report gateway/backend deploy skew: one metric per degrade, one log per process.

The fallback telemetry fires on every degrade (``backend/AGENTS.md`` rule
10 / ``docs/agents/fallback-telemetry.md``: a branch that changes mode MUST
call ``record_fallback``), because ``omi_fallback_total`` is how operators
see how much embeddings traffic and ledger spend is bypassing the gateway
while the skew lasts. The narrative ERROR log stays once per process: the
condition holds until the gateway is redeployed, the callers behind it run
thousands of embeddings an hour, and the gateway's own access log keeps
counting the 404s, so nothing is lost by not repeating ourselves there.

### `_hash_key(api_key: str) -> str`

Derive a safe cache key from an API key. Never store raw keys in memory.

### `_cached_openai_chat(model: str, api_key: str, ctor_kwargs: Dict[str, Any]) -> ChatOpenAI`

### `_cached_anthropic(api_key: str) -> anthropic.AsyncAnthropic`

### `_cached_anthropic_chat(model: str, api_key: str, ctor_kwargs: Dict[str, Any]) -> ChatAnthropic`

### `_create_byok_client(model: str, provider: str, byok_key: str, streaming: bool = False, feature: str = '', request_timeout: float | None = None, max_retries: int | None = None) -> Optional[BaseChatModel]`

Create a ChatOpenAI using the user's BYOK key. Returns None if BYOK not supported for this provider.

Callers that need a bounded transport deadline (e.g. viewed-lane translation)
pass request_timeout/max_retries explicitly; these override the chat-agent
defaults. The cache key includes ctor kwargs, so bounded and default clients
never collide.

### `_effective_byok_provider(model: str, provider: str) -> str`

Return the credential provider required by the resolved route.

### `_byok_fallback_model(provider: str) -> str`

### `_get_or_create_openai_llm(model_name: str, streaming: bool = False) -> ChatOpenAI`

### `_get_or_create_openrouter_llm(model_name: str, streaming: bool = False, temperature: Optional[float] = None) -> ChatOpenAI`

### `_create_legacy_llm_mini() -> ChatOpenAI`

### `_get_encoding()`

`@lru_cache(maxsize=1)`

### `_embeddings_gateway_mode() -> bool`
