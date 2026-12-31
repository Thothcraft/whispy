# `utils.retrieval.tools.demand_processing_tools`

<small>`utils/retrieval/tools/demand_processing_tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/demand_processing_tools.py)</small>

Explicit fresh-conversation demand, shared by app and messaging chat.

## Functions

### `process_recent_conversations(config: RunnableConfig, hours: int = 6, limit: int = 20) -> str`

`@tool`

Process your recent pending conversations before answering about fresh events.

Bounded to the last six hours and twenty obligations. Returns progress;
ready=false means processing is pending and must not be described as complete.
