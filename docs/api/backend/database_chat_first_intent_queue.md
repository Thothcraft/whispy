# `database.chat_first_intent_queue`

<small>`database/chat_first_intent_queue.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/chat_first_intent_queue.py)</small>

Chat-first ready-intent drain: substrate sort plus per-item isolation.

Kept out of ``chat_first_intents.py`` so that 1,500-line file does not grow.

**`T`** = `TypeVar('T')`


## Functions

### `sort_ready_intents(intents: Sequence[Any], *, priority_of: Callable[[Any], int]) -> List[Any]`

### `drain_intent_batch(items: Iterable[T], process_one: Callable[[T], ProcessOutcome]) -> None`
