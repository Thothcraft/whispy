# `utils.retrieval.tools.result_bounds`

<small>`utils/retrieval/tools/result_bounds.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tools/result_bounds.py)</small>

Shared size bounds for agentic retrieval tool results.

A chat tool that formats every matched row into one string can flood the model's context when
a broad query matches a huge set ("what do you know about me" pulls every memory; "analyze my
last 30 days" pulls every conversation). The oversized tool result then makes the model freeze
or refuse with "that's quite a bit of information to process at once" (issue #4927). These
helpers cap the row count and the raw character size, and append a note telling the model to
summarize what it has and offer to narrow.

**`T`** = `TypeVar('T')`

**`MAX_RESULT_CHARS`** = `60000`


## Functions

### `cap_items_for_llm(items: List[T] | None, max_items: int) -> Tuple[List[T], int, bool]`

Keep at most ``max_items`` rows for the chat model.

Callers pass rows in their chosen order, so this keeps a prefix without inferring relevance.
Returns ``(capped_list, total_found, truncated)`` where ``truncated`` is True when some rows
were dropped.

### `bounded_result(result: object, truncated: bool, noun: str = 'results', *, order: str | None = None, shown: int | None = None) -> str`

Apply a hard character budget and, when the set was truncated, append a note telling the
model to summarize what it has and to offer to narrow, so it answers instead of freezing.

The note deliberately does not state a total count: callers may pass an already-paginated
page whose length is not the true total, so claiming a total would mislead (cubic on #8527).
