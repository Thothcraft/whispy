# `utils.llm.private_context`

<small>`utils/llm/private_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/private_context.py)</small>

Private-context classification for provider-executed tool gating.

A tool the model provider runs on its own infrastructure never reaches the
in-process tool executor, so every allowlist, SSRF and redirect control attached
to that executor stops at the trust boundary. Anthropic's server-side
``web_search`` is the case in tree: Anthropic performs the lookup and the query
string leaves for a third party, so whatever the request already carries can be
carried out inside it. Prompt text is not a control over that. The decision to
offer such a tool has to be made where the request is composed, from the
request's own contents.

Classification here reads **literal wire shapes** — which producer emitted each
tool result — and never the content of the messages. A producer this module
cannot positively identify as public-safe is private, so a newly added tool is
private until someone deliberately allowlists it.

Two wire shapes reach this module:

* OpenAI chat-completions (``routers/desktop_chat.py``): assistant messages
  carry ``tool_calls`` with ``id`` and ``function.name``; results arrive as
  ``role: 'tool'`` messages keyed by ``tool_call_id``.
* Anthropic native (the direct lane in ``utils/retrieval/agentic.py``):
  assistant content carries ``type: 'tool_use'`` blocks with ``id`` and
  ``name``; results arrive as ``type: 'tool_result'`` blocks keyed by
  ``tool_use_id``.

Both answer the same question, so both live here rather than being re-derived
per surface.

## Functions

### `flatten_text_blocks(content: object) -> str`

Flatten a message ``content`` field to plain text.

Accepts either a bare string or a list of typed blocks, and ignores every
block that is not text (images, tool results) — those carry no instruction
text to inspect.

### `openai_messages_carry_private_tool_output(messages: object, *, public_safe_tools: frozenset[str], inline_private_markers: Iterable[str] = ()) -> bool`

Whether OpenAI-shaped *messages* already carry private tool output.

``inline_private_markers`` covers hosts that splice tool output into a user
turn behind a literal marker instead of sending a ``tool`` message, so the
same private data reaches the request with no ``tool_call_id`` to classify.

### `anthropic_messages_carry_private_tool_output(messages: object, *, public_safe_tools: frozenset[str]) -> bool`

Whether Anthropic-shaped *messages* already carry private tool output.

Mirrors :func:`openai_messages_carry_private_tool_output` across the native
content-block contract: ``tool_use`` blocks name the producer, and the
``tool_result`` blocks that quote a ``tool_use_id`` carry what it returned.
A ``tool_result`` whose producer is unknown — no matching ``tool_use``, or a
name outside *public_safe_tools* — is private.

### `without_tool_named(tool_schemas: object, name: str) -> list`

Drop every tool schema carrying *name* from a request's tool list.

Withholding a provider-executed tool means composing the request without it;
there is no per-request "disable" flag to set.
