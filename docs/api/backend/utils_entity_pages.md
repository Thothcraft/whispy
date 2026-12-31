# `utils.entity_pages`

<small>`utils/entity_pages.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/entity_pages.py)</small>

Bounded, owner-scoped entity projections over the existing graph and ledger.

Person identity is person:{people id}; projects use workstream ids verbatim.
Organization already fits knowledge_nodes.node_type (an unrestricted string),
so no migration is needed. Summaries are a derived dream cache only.

**`MAX_RELATED`** = `30`

**`MAX_FACT_LOOKUP_IDS`** = `20`

**`MAX_FACT_LOOKUP_QUERIES`** = `20`


## Functions

### `resolve_entity(uid: str, entity_id: str) -> dict`

### `entity_ref(uid: str, entity_id: str) -> EntityRef`

### `project_refs(uid: str) -> list[EntityRef]`

### `conversation_entities(uid: str, conversation_id: str) -> list[EntityRef]`

### `get_entity_page(uid: str, entity_id: str) -> EntityPage`

### `write_entity_summary(uid: str, entity_id: str, summary: str, *, updated_at: datetime | None = None) -> None`

Dream writer: the cache never replaces authoritative facts.

### `save_user_fact(uid: str, entity_id: str, text: str, *, action_id: str | None = None, predicate: str | None = None) -> str`

Canonical direct-user append, authority 600; never a legacy projection write.

### `correct_entity(uid: str, entity_id: str, text: str) -> None`

## Internal functions

### `_id(value: str) -> str`

### `_facts(uid: str, entity_ids: list[str], conversation_cache: dict[str, dict]) -> tuple[list[Fact], list[Fact], set[str]]`

### `_title(conversation: dict) -> str`

### `_entity_page_conversation_page(uid: str) -> dict[str, dict]`

Read one bounded, lean conversation page without photo or transcript hydration.

### `_entity_ids_for_conversation(uid: str, conversation: dict, *, graph_citations: bool = True) -> list[str]`
