# `utils.retrieval.tools.edit_tools`

<small>`utils/retrieval/tools/edit_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/edit_tools.py)</small>

Shared user-requested edits; domain services remain the mutation authority.

## Functions

### `owner(config)`

### `update_conversation(conversation_id: Optional[str] = None, correction: str = '', title: Optional[str] = None, overview: Optional[str] = None, *, config: RunnableConfig) -> str`

`@tool`

Change a conversation title and/or overview only when the user asks or confirms a proposed correction.

Omit conversation_id to use the user-attached conversation; otherwise use an
owned ID attached or returned by search/read in this turn. correction is the user's confirmed
correction, stored as a durable note used on later reprocessing. Never rewrite
a transcript or delete a whole conversation. Returns a structured undo receipt.

### `rename_person(person_id: str, name: str, *, config: RunnableConfig) -> str`

`@tool`

Rename a person only when the user asks or confirms a proposed correction.

Retrieve the owned person ID first. Reuses the MCP rename implementation,
retaining the previous name as an alias. Undo restores the prior name and aliases.

### `edit_memory(memory_id: str, content: str, *, config: RunnableConfig) -> str`

`@tool`

Edit a saved memory only when the user asks or confirms a proposed correction.

Retrieve the owned memory ID first. Uses the same MemoryService method as MCP,
preserving canonical correction history. Returns a structured undo receipt.

### `delete_memory(memory_id: str, *, config: RunnableConfig) -> str`

`@tool`

Remove a memory from current knowledge only when the user asks or confirms.

Retrieve the owned memory ID first. This is reversible removal, preserving
canonical history; it is not permanent privacy erasure. Use app privacy
controls for permanent erasure. Returns a structured undo receipt.

## Internal functions

### `_configurable(config: Any) -> Dict[str, Any]`
