# `utils.retrieval.tools.preference_tools`

<small>`utils/retrieval/tools/preference_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/preference_tools.py)</small>

Tools for learning and saving user preferences during conversation.

**`PREFERENCE_DUPLICATE_THRESHOLD`** = `0.9`


## Functions

### `preference_duplicate_message(preference: str, hits: Optional[list]) -> Optional[str]`

Return a skip message when hits prove a duplicate preference.

Scoreless canonical search hits must not suppress unrelated preferences.
Exact normalized content matches always count; numeric scores only count when
the search result actually carries a relevance field.

### `save_user_preference_tool(preference: str, slot: str = '', replace_memory_id: str = '', user_stated: bool = False, config: RunnableConfig = None) -> str`

`@tool`

Save a learned user preference or personal detail for future conversations.

Call this when you learn something about the user's preferences, habits, or
personal details that would be useful to remember across conversations. Examples:
- "Prefers Google Calendar over Outlook"
- "Default meeting length is 30 minutes"
- "Works at Acme Corp as a product manager"
- "Prefers metric units over imperial"

Do NOT save ephemeral information (today's mood, current task).
Do NOT save something already known from existing memories. When the user
corrects an existing memory, find its ID with get_memories_tool or
search_memories_tool and pass replace_memory_id. Set user_stated only for a
preference directly asserted by the user in this conversation, never for
an inference from context or third-party speech.
Do NOT ask for confirmation — just save it silently when you learn it.

Args:
    preference: A clear, concise statement of the preference or personal detail.
    slot: Optional canonical registry slot (for example ``home_city`` or
        ``occupation``). Unknown names are stored unslotted and remain
        searchable; do not invent new slot names.
    replace_memory_id: Existing memory ID to correct instead of appending.
    user_stated: Whether the user directly asserted this preference.

## Internal functions

### `_capture_app_memory_write(**kwargs)`

### `_agent_config() -> Optional[Dict[str, Any]]`

Retrieve the agent config dict from the context var, or None if unset.

### `_get_uid(config: RunnableConfig) -> str`

Extract user ID from config or context variable.

### `_write_provenance(uid: str, preference: str, config: RunnableConfig) -> LedgerProvenance`

Build retry-stable provenance without treating an inference as a user assertion.

### `_save_compatibility_preference(uid: str, preference: str, *, user_stated: bool, firestore_client: Any) -> str`

Write through the released compatibility seam while its mode is active.

The ledger is an explicit writer-mode migration target, not a drop-in
replacement for the default writer.  Keeping this payload free of ledger
fields is important: ``MemoryService`` classifies it as a compatibility
write and the canonical adapter enforces that classification against the
per-user writer control state.
