# `utils.llm.summary_embeddings`

<small>`utils/llm/summary_embeddings.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/summary_embeddings.py)</small>

Isolated summary embedding IO; preserve chat routing and notes checkpoint identity.

## Functions

### `embed_query_once(text: str, *, deadline_monotonic: float) -> List[float]`

Optional summary IO: one key, no fallback/retry, cancellable absolute deadline.

## Internal functions

### `_embeddings_gateway_mode() -> bool`
