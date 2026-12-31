# `utils.llm.model_config`

<small>`utils/llm/model_config.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/model_config.py)</small>

Model/profile configuration for backend LLM feature routing.

This module is the source of truth for feature → (model, provider) routing.
Provider-specific client construction lives in ``providers.py``; callers should
continue to use ``clients.get_llm(feature)``.

**`BYOK_GEMINI_MODEL`** = `'gemini-3.5-flash-lite'`

**`BYOK_OPENAI_MODEL`** = `'gpt-4o-mini'`

**`_BYOK_MODEL_PROFILE`** = `{**_TWO_TIER_MODEL_PROFILE, **_BYOK_OPENAI_ROUTES, **_BYOK_GEMINI_ROUTES}`

**`_PERPLEXITY_ONLY_FEATURES`** = `{'web_search'}`

**`_CACHE_KEY_MODEL_PREFIXES`** = `('gpt-5', 'gpt-4o', 'o1', 'o3', 'o4')`

**`_CACHE_RETENTION_MODEL_PREFIXES`** = `('gpt-5', 'o1', 'o3', 'o4')`

**`_STRUCTURED_OUTPUT_FEATURES`** = `{'chat_extraction', 'proactive_notification', 'conv_app_select', 'external_structure', 'trends', 'what_matters_now', 'tr`

**`STRUCTURED_OUTPUT_FEATURES`** = `_STRUCTURED_OUTPUT_FEATURES`

**`FOREGROUND_REQUEST_TIMEOUT_SECONDS`** = `60.0`

**`_FOREGROUND_TIMEOUT_FEATURES`** = `frozenset({'conv_structure', 'conv_app_result', 'daily_summary', 'memory_l1'})`


## class `ExplicitRouteRef`

Decorators: `dataclass(frozen=True)`

- **`feature`** = `str`
- **`model`** = `str`
- **`provider`** = `str`
- **`options`** = `Dict[str, object]`

## class `AutoLaneRouteRef`

Decorators: `dataclass(frozen=True)`

- **`feature`** = `str`
- **`lane_id`** = `str`

## class `UnknownLLMFeature(KeyError)`

A feature has no explicit map entry. Fail closed; never fall through to luna.

### `__init__(self, feature: str) -> None`

## Functions

### `validate_no_prohibited_company_paid_models(profiles: Dict[str, Dict[str, Tuple[str, str]]], pinned: Dict[str, Tuple[str, str]]) -> None`

Fail closed when a company-paid profile or pin resolves a Pro/image model (SCA-481).

Pro-text and image-output Gemini shapes are PayGo-only SKUs with no
reservation behind them; managed (company-paid) profiles and pinned
features — extraction, proactivity, summarization, every managed feature —
must never resolve one. BYOK pays for what it asks, so the byok profile is
exempt.

### `get_model_config(feature: str) -> Tuple[str, str]`

Get the (model, provider) tuple for a feature.

Resolution order: pinned > active profile. Unknown features raise UnknownLLMFeature.

### `get_model(feature: str) -> str`

Get the model name for a feature from the active Model QoS profile.

Resolution order: pinned > active profile. Unknown features raise UnknownLLMFeature.

Args:
    feature: Feature name (e.g. 'conv_action_items', 'chat_agent').

Returns:
    Model name string (e.g. 'gpt-x-luna', 'claude-sonnet-4-6').

### `get_provider(feature: str) -> str`

Get the provider for a feature from the active Model QoS profile.

Returns:
    Provider string: 'openai', 'gemini', 'openrouter', 'anthropic', 'perplexity'.

### `get_route_options(feature: str, model: str, provider: str) -> Dict[str, object]`

Return provider/model construction options for a resolved route.

### `feature_request_timeout(feature: str) -> float | None`

Return the request deadline a feature needs, or None to use the client default.

Only features whose generation cannot finish inside the background gateway transport
deadline declare one (see _FOREGROUND_TIMEOUT_FEATURES). Callers may still pass an
explicit request_timeout to get_llm; this is the default when they do not.

### `get_route_ref(feature: str) -> RouteRef`

Return the typed route reference for a feature without changing legacy routing.

Existing features resolve to explicit provider/model refs by default. Auto-lane
refs are opt-in through _AUTO_LANE_FEATURES and are not used by get_model(),
get_provider(), or get_llm(). Unknown features raise before the auto-lane map
is consulted, so an unmapped name cannot fail open onto a lane.

### `uses_explicit_cache_and_chat_sanitizer(model: str) -> bool`

True when a model keeps the explicit-cache fields and the chat-completions sanitizer.

gpt-5.6-sol and gpt-5.6-terra match the family prefix. The canonical Luna
id does not, so it is compared exactly. Callers attach prompt_cache_options,
keep cache breakpoints, skip legacy prompt_cache_retention, and sanitize
chat-completions tool effort and temperature.

### `supports_prompt_cache(model: str) -> bool`

Whether a model supports OpenAI prompt-cache routing (prompt_cache_key).

### `supports_cache_retention(model: str) -> bool`

Whether a model supports 24h OpenAI prompt-cache retention (prompt_cache_retention='24h').

### `is_structured_output_feature(feature: str) -> bool`

### `is_anthropic_only_feature(feature: str) -> bool`

### `is_perplexity_only_feature(feature: str) -> bool`

### `get_active_profile_name() -> str`

### `get_active_profile() -> Dict[str, Tuple[str, str]]`

### `get_all_configured_features() -> set[str]`

### `get_byok_profile() -> Dict[str, Tuple[str, str]]`

### `get_byok_provider(feature: str) -> str`

Return the provider selected for this feature when an enrolled BYOK key is present.

### `get_byok_profile_name() -> str`

### `get_openrouter_temperatures() -> Dict[str, float]`

### `get_pinned_features() -> Dict[str, Tuple[str, str]]`

### `get_anthropic_only_features() -> set[str]`

### `get_perplexity_only_features() -> set[str]`

## Internal functions

### `_get_model_config(feature: str) -> Tuple[str, str]`

Get the (model, provider) tuple for a feature. Internal — used by get_llm/get_model/get_provider.

Resolution order: pinned > active profile. Unknown features raise UnknownLLMFeature.
