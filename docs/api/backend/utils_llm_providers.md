# `utils.llm.providers`

<small>`utils/llm/providers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/providers.py)</small>

Provider-specific chat model construction for LLM feature routing.

This module owns the mechanics of turning a resolved provider/model route into a
LangChain ``BaseChatModel``. Keep product features out of this file: callers
should route by feature through ``utils.llm.clients.get_llm()`` and let the model
configuration decide which provider/model to use.

**`GEMINI_OPENAI_BASE_URL`** = `'https://generativelanguage.googleapis.com/v1beta/openai/'`


## class `OpenAICompatibleProviderConfig`

Configuration for providers served through ChatOpenAI-compatible APIs.

Decorators: `dataclass(frozen=True)`

- **`name`** = `str`
- **`api_key_env`** = `str`
- **`base_url`** = `Optional[str]`
- **`default_headers`** = `Dict[str, str]`
- **`prefix_google_models`** = `bool`

## Functions

### `get_openai_api_key() -> str`

Return the platform OpenAI credential at the provider boundary.

### `get_or_create_openai_compatible_llm(provider: str, model_name: str, streaming: bool = False, options: Optional[Dict[str, Any]] = None) -> ChatOpenAI`

Get or create a cached ChatOpenAI-compatible chat model.

### `get_or_create_omi_gateway_llm(lane_id: str, streaming: bool = False, options: Optional[Dict[str, Any]] = None, *, feature: str | None = None) -> ChatOpenAI`

Get or create a cached LangChain chat model backed by the Omi LLM gateway.

### `get_or_create_gemini_llm(model_name: str, streaming: bool = False, thinking_budget: Optional[int] = None) -> BaseChatModel`

Get or create a cached ChatGoogleGenerativeAI for a Gemini model via native SDK.

Routing priority:
  1. USE_VERTEX_AI=true + GOOGLE_CLOUD_PROJECT → Vertex AI
  2. GEMINI_API_KEY set → AI Studio
  3. Neither → placeholder that fails at invoke time (unit tests)

BYOK users still go through the OpenAI-compatible Gemini endpoint in clients.py.

### `get_default_client(model: str, provider: str, streaming: bool, options: Optional[Dict[str, Any]] = None) -> BaseChatModel`

Get the cached default client for a model/provider combo.

## Internal functions

### `_chat_google_generative_ai_cls()`

### `__getattr__(name: str) -> object`

### `_cache_key(provider: str, model_name: str, streaming: bool, options: Dict[str, Any]) -> tuple`

### `_api_model_name(provider_config: OpenAICompatibleProviderConfig, model_name: str) -> str`
