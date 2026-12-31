# `utils.retrieval.web_search_gate`

<small>`utils/retrieval/web_search_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/web_search_gate.py)</small>

Per-request gate for Anthropic server-side web_search on the agentic path.

Anthropic executes ``web_search`` on its own infrastructure, so the query never
reaches the in-process tool executor and leaves the trust boundary without any
SSRF or allowlist control. After a private tool result is in the transcript, an
injected instruction can place that data into the query.

The opening request is always clean: ``_messages_to_anthropic`` emits text-only
turns, and taint only appears *during* the loop as tool results are appended.
The offer is therefore re-decided before each provider request and latched once
withheld. Do not hoist the check out of the loop to keep the prompt-cache prefix
stable — a hoisted check can never observe the taint it exists to catch.

``tool_search_tool_regex`` is deliberately not gated: it is provider-executed
too, but it resolves inside Anthropic and reaches no third party.

**`SERVER_WEB_SEARCH_NAME`** = `'web_search'`

**`WEB_SEARCH_TOOL`** = `{'type': 'web_search_20260209', 'name': SERVER_WEB_SEARCH_NAME, 'max_uses': 5}`

**`PUBLIC_SAFE_AGENT_TOOLS`** = `frozenset({'get_omi_product_info_tool'})`


## Functions

### `request_tools_after_private_taint(tool_schemas: object, messages: object, *, withheld: bool) -> tuple[list, bool]`

Return the tool list for this provider request and the latched withhold flag.
