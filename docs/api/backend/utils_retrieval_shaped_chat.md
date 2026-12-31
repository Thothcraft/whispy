# `utils.retrieval.shaped_chat`

<small>`utils/retrieval/shaped_chat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/shaped_chat.py)</small>

Shaped app/channel execution with bounded, cacheable context assembly.

## class `_ShapedToolsStopped(Exception)` *(internal)*

## Functions

### `async run_shaped_chat_stream(system_prompt, messages, tool_schemas, tool_registry, callback, full_response, safety_guard, configurable, *, shadow = False) -> Optional[str]`
