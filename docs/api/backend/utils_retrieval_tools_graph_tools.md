# `utils.retrieval.tools.graph_tools`

<small>`utils/retrieval/tools/graph_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/graph_tools.py)</small>

Bounded read-only knowledge-graph traversal for agentic chat (WS-N).

## Functions

### `traverse_knowledge_graph_tool(entity: str, hops: int = 1, config: RunnableConfig = None) -> str`

`@tool`

Traverse the user's knowledge graph to find related entities and relationships.

Use this for multi-hop relationship questions that flat memory search cannot answer,
e.g. "how does my job relate to where I live?" or "who is connected to project X?".

Read-only: never modifies the graph. Bounded to at most 2 hops with fan-out caps.

Args:
    entity: Entity name or alias to start from (person, place, organization, concept).
    hops: How many relationship hops to expand (1 or 2; values above 2 are capped).

Returns:
    Connected subgraph of relationships with cited long-term memory atoms.

## Internal functions

### `_agent_config() -> Optional[Dict[str, Any]]`

Retrieve the agent config dict from the context var, or None if unset.

### `_resolve_uid(config: RunnableConfig | None) -> Optional[str]`
