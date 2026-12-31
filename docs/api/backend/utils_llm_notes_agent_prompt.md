# `utils.llm.notes_agent_prompt`

<small>`utils/llm/notes_agent_prompt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_agent_prompt.py)</small>

Agentic meeting-notes prompt, tool schemas and message layout. Pure: no I/O.

Cache-friendly by construction. Every request is laid out as

    system  shared contract + INSTRUCTIONS     (identical for every user; the shaped Mount)
    tools   TOOL_SCHEMAS                       (identical for every user)
    system  PERSONAL LEXICON + ACCOUNT OWNER   (stable per user; cache breakpoint)
    user    EVIDENCE PACKET + TRANSCRIPT       (stable per conversation; cache breakpoint)
    ...     tool turns                         (append-only)

Nothing volatile (current time, request ids, counters) may enter the first three
blocks; :func:`owner_message` takes only per-user inputs so a change in
conversation data cannot move the per-user prefix. The owner lab replays this
module unchanged against local snapshots.

**`PROMPT_VERSION`** = `'notes-agent-v9'`

**`LEGACY_PROMPT_VERSION`** = `'notes-agent-v9-legacy'`

**`SUBMIT`** = `'submit_notes'`

**`VIEW_SCREENSHOT`** = `'view_screenshot'`

**`OWNER_PROFILE_CHARACTERS`** = `1500`

**`NESTED_EXAMPLE`** = `'- Pilot pricing\n  - Maya proposed $40 per seat for the first 50 seats\n  - The owner preferred usage-based pricing; no`

**`INSTRUCTIONS`** = `'You write meeting notes for the account owner (named under ACCOUNT OWNER) from a conversation Omi recorded.\n\nYour job`

**`_STR`** = `{'type': 'string'}`

**`_INT`** = `{'type': 'integer'}`

**`_WHEN`** = `{'type': 'string', 'description': 'ISO 8601 UTC time ending in Z, like the packet times; omit to use this conversation w`

**`_IDS`** = `{'type': 'array', 'items': _STR}`

**`SUBMIT_SCHEMA`** = `_fn(SUBMIT, 'Submit the finished notes. Call exactly once, when done. A rejected submission explains what to fix.', {'ti`

**`READ_TOOL_NAMES`** = `frozenset((schema['function']['name'] for schema in READ_TOOL_SCHEMAS))`


## Functions

### `instructions_for_run() -> str`

### `tools_for_run() -> tuple[dict[str, Any], ...]`

### `version_for_run() -> str`

### `owner_block(*, lexicon: str, owner_name: Optional[str], owner_profile: str) -> str`

Per-user stable text. Inputs must not carry per-conversation or time-varying values.

### `owner_message(*, lexicon: str, owner_name: Optional[str], owner_profile: str, explicit_cache: bool) -> dict`

The per-user stable message that follows the shared instructions and tools.

### `conversation_seed(packet: Mapping[str, Any], capture_evidence: str, *, explicit_cache: bool) -> dict[str, Any]`

Packet first, transcript last: the whole seed is reused by every agent turn.

### `screenshot_message(frame_id: str, offset_label: str, data_url: str) -> dict[str, Any]`

### `cache_key_material(owner: Mapping[str, Any]) -> str`

The stable bytes (instructions, tools, owner block) that name the per-user cache entry.

## Internal functions

### `_fn(name: str, description: str, properties: dict[str, Any], required: list[str]) -> dict[str, Any]`

### `_with_breakpoint(text: str) -> list[dict[str, Any]]`
