# `database.summary_vector_transport`

<small>`database/summary_vector_transport.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/summary_vector_transport.py)</small>

Single-attempt, cancellable Pinecone requests for optional owner summaries only.

## class `SummaryVectorIndex`

Keep owner routing outside the transport; never mutate the shared index.

### `__init__(self, index: Any)`

### `query(self, *, _request_timeout: float, **kwargs: Any) -> Any`
