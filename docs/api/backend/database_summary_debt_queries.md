# `database.summary_debt_queries`

<small>`database/summary_debt_queries.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/summary_debt_queries.py)</small>

Indexed summary-debt phases; cursors never need a document read.

## Functions

### `due_conversations(*, now: float, phase: Phase = 'newest', limit: int = 100, after: dict[str, Any] | None = None, firestore_client: Any = None) -> list[Any]`
