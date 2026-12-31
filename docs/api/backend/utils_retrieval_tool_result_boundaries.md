# `utils.retrieval.tool_result_boundaries`

<small>`utils/retrieval/tool_result_boundaries.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tool_result_boundaries.py)</small>

Safety boundaries for chat tool results passed back into model context.

**`CHAT_MEMORY_TOOL_NAMES`** = `frozenset({'get_memories_tool', 'search_memories_tool'})`

**`CHAT_MEMORY_SAFE_NO_RESULT`** = `'No memories available for this request.'`


## Functions

### `preserve_chat_memory_tool_result_boundary(tool_name: str, result: str) -> str`

Fail closed if memory memory evidence markers appear without the full quoted boundary.

The Anthropic tool caller passes string tool output directly back into the
model as `tool_result.content`. memory chat memory adapters intentionally emit
untrusted evidence as bounded `content_quoted=...` records. This guard keeps
downstream caller/wrapper changes from partially preserving those records
while dropping the boundary notice, policy marker, source marker, or Archive
default-unavailable marker.

## Internal functions

### `_looks_like_memory_memory_evidence(text: str) -> bool`

### `_has_required_memory_memory_boundary(text: str) -> bool`
