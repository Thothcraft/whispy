# `utils.memory.category_reads`

<small>`utils/memory/category_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/category_reads.py)</small>

Sparse category windows inside one admitted universal memory read operation.

## Functions

### `read_category_window(read_window: Callable[..., list[Any]], uid: str, *, limit: int, offset: int, category_filter: set[str], max_window: int, budget: ListReadBudget | None = None, **kwargs: Any) -> list[Any]`
