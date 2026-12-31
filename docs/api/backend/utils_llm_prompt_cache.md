# `utils.llm.prompt_cache`

<small>`utils/llm/prompt_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/prompt_cache.py)</small>

Shared prompt-cache markings for agent harnesses and gateway providers.

The gateway translates these same boundaries into Vertex cachedContents, with
owner isolation and model-specific thresholds. The helpers below retain the
OpenAI-compatible wire contract for existing callers.

The provider only serves a cache READ from a prefix that ends on a message
boundary or on an explicit ``prompt_cache_breakpoint``. A prompt whose stable
text is packed into the same message as volatile text (a per-frame timestamp,
a screenshot) therefore has no readable boundary at all: every call is charged
a full cache WRITE and no call can ever hit. Cache writes are billed at a
premium over fresh input, so an unreadable write is strictly worse than not
caching, and the breakpoint is what makes the write worth paying for.

The provider also ignores any cached prefix shorter than
``EXPLICIT_CACHE_MINIMUM_TOKENS``. Marking a block under that floor buys
nothing, so callers preflight with :func:`has_cacheable_prefix` first.

**`EXPLICIT_CACHE_MINIMUM_TOKENS`** = `1024`

**`EXPLICIT_CACHE_MINIMUM_CHARACTERS`** = `EXPLICIT_CACHE_MINIMUM_TOKENS * 4`

**`EXPLICIT_CACHE_OPTIONS`** = `{'mode': 'explicit', 'ttl': '30m'}`

**`EXPLICIT_CACHE_BREAKPOINT`** = `{'mode': 'explicit'}`


## Functions

### `model_supports_explicit_cache(model: Any) -> bool`

Check the resolved model, unwrapping bindings and dev shadow clients.

get_llm records its final BYOK-resolved model in callback metadata because
a gateway client's model_name is an auto-lane ID, not the provider model.
Unknown identities fail closed; injected clients use their concrete name.

### `has_cacheable_prefix(content: str) -> bool`

Conservative preflight: is this block worth marking for a cache write?

### `gpt56_explicit_cache_enabled() -> bool`

May this process put ``prompt_cache_options`` on a request at all?

True when the gateway lanes (which pin the GPT-5.6 family) are the route and
the model supports it. Whether a given prefix earns a breakpoint is a
separate, per-caller question.

Sending :data:`EXPLICIT_CACHE_OPTIONS` with *no* breakpoint is not a no-op:
it is how a request whose prompt has no reusable prefix opts out of the
provider's automatic caching, which otherwise bills much of the prompt at
the cache-write premium for a write nothing can ever read back.

### `cache_write_opt_out_options() -> dict[str, str] | None`

Options for a prompt with no reusable prefix: explicit mode, no breakpoint.

Not a no-op and not the same as sending nothing. A GPT-5.6 request that
carries no ``prompt_cache_options`` gets the provider's automatic caching,
which writes a long prompt on every call and bills those tokens at the
write premium — and when the prompt's stable head is under
``EXPLICIT_CACHE_MINIMUM_TOKENS`` no later call can ever read that write
back. Explicit mode without a breakpoint declares "cache nothing here" and
returns the request to the plain input rate. It adds no field to the
messages and changes no prompt bytes.

None under BYOK: a BYOK key can route a feature off GPT-5.6 entirely, where
this is not a field the provider accepts.

### `with_cache_write_opt_out(runnable: Any) -> Any`

Bind the opt-out to an already-structured runnable, which is the only order that works.

``BaseChatModel.bind`` returns a ``RunnableBinding``, and ``RunnableBinding``
defines no ``with_structured_output`` of its own: the attribute lookup
forwards to the unbound model and every bound kwarg is silently dropped.
Binding first therefore produces a request with no cache options at all, and
nothing raises — measured against langchain_openai, ``_generate`` receives
``{'response_format': ...}`` and no ``extra_body``. Bind last and it arrives.
Callers that invoke the model directly, or pipe it into a chain, keep the
binding either way and do not need this.

### `bind_explicit_cache(runnable: Any, *, cache_key: str | None = None) -> Any`

Bind the GPT-5.6 explicit-cache contract AFTER ``with_structured_output``.

Same bind-last rule as :func:`with_cache_write_opt_out`. ``get_llm(...,
prompt_cache_options=..., cache_key=...)`` binds first, and a subsequent
``with_structured_output`` silently drops those kwargs — the request then
carries a breakpoint in the messages and no ``prompt_cache_options``, which
GPT-5.6 does not treat as a cacheable explicit prefix. Bind the already-
structured runnable instead.

### `prefix_cache_key(namespace: str, stable_text: str, *, owner_uid: str | None = None) -> str`

Routing key derived from the prefix bytes themselves.

Same bytes -> same key, so two callers that build an identical prefix land
on the same cache entry, and an edit to the prefix can never route onto the
entry its previous wording wrote. Carries no prompt content.

### `content_parts_with_breakpoint(stable_text: str, volatile_text: str) -> list[dict[str, Any]]`

One message's text as two parts, with the readable break between them.

The concatenation is the caller's original prompt byte-for-byte; only where
the cache boundary sits is new. A breakpoint on the volatile part could
never be read, so there is deliberately only one.

### `has_explicit_breakpoint(messages: object) -> bool`

Has some caller already marked its own prefix in these messages?

### `apply_cache_write_opt_out(body: dict[str, Any], *, marked_messages: object = None) -> None`

Default an outbound request body to the opt-out, without overriding a caller.

Three ways a caller can have made a deliberate choice, all of which win:
its own ``prompt_cache_options``; a ``prompt_cache_key``, which is how a
pre-5.6 caller asks for implicit caching (adding explicit-mode options on
top would silently turn that request into a non-cache one — see
``accounting.cache_requested_for_openai_request``); or a breakpoint in its
messages.

``marked_messages`` is the message list to scan for that breakpoint. Pass the
caller's ORIGINAL messages when ``body`` holds a translated copy: a
translation that normalizes content parts drops the breakpoint, and scanning
the copy would then miss a marking the caller really made.

### `marked_prefix_request(namespace: str, stable_text: str, volatile_text: str) -> tuple[str | None, list[Any] | None]`

``(cache_key, messages)`` for a two-part prompt, or ``(None, None)``.

``(None, None)`` whenever the stable head is under the provider's floor: a
breakpoint there buys a write no later call can read, which costs more than
not caching at all. The returned messages are one user turn whose parts
concatenate to ``stable_text + volatile_text`` — the caller's original
prompt, unchanged.

### `chat_cache_options()`

Chat TTL config is constrained to the gateway/provider's supported contract.

## Internal functions

### `_byok_request() -> bool`
