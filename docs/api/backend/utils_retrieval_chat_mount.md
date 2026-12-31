# `utils.retrieval.chat_mount`

<small>`utils/retrieval/chat_mount.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/chat_mount.py)</small>

Stable chat mount shared by app and channel invocations.

**`EDIT_GUARDRAIL`** = `"Edit or delete saved items only when the user explicitly asks,\nor after you propose a correction and the user confirms`

**`_CHAT_RETRIEVAL_SKILL`** = `"Use conversation search for events and memory retrieval for\nfacts/preferences. Start with the user's time window; wide`

**`_CHAT_TOOL_SKILL`** = `"Use attached file IDs with search_files_tool when relevant.\nFetch user-provided URLs before relying on them. Use conne`


## Functions

### `chat_mount(tool_schemas: list, *, deadline_seconds: float = 150.0) -> Mount`

### `chat_request_messages(messages: list, configurable: dict) -> list`

Put trusted routing after cached history, before the assembled current request.

### `chat_scope_system_blocks(configurable: dict) -> list`

Keep Anthropic attachment routing outside the cacheable system block.

### `chat_turn_configurable(uid, tz, messages, chat_session, context, *, thread_id, frame_config = None, conversations_collected, evidence_references, safety_guard, client_kind, tools, projection = None) -> dict`

Bind the shared turn's routing, evidence collectors and fresh owned-ref registry.

### `async load_legacy_prompt_for_surface(loader, uid, app, messages, *, context, tz, platform, blocking = run_blocking)`

Only app runners consume the legacy prompt; channels own a shaped mount.

Keep the loader injectable so the existing app prompt/parity seams remain
intact. Channel calls avoid its discarded memory/context and prompt IO.
