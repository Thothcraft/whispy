# `utils.episodes.composer_default_context_io`

<small>`utils/episodes/composer_default_context_io.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/composer_default_context_io.py)</small>

Bounded Firestore reads for deterministic episode background, composer only.

Every reference starts at users/{uid}; no external calendar API or model call.
Single-field range/equality queries use existing automatic indexes.

## Functions

### `people(uid: str, ids: Sequence[str], budget: ReadBudget, *, firestore_client: Any = None) -> list[dict]`

### `calendar(uid: str, members: Sequence[Mapping[str, Any]], budget: ReadBudget, *, firestore_client: Any = None) -> list[dict]`

### `prior(uid: str, members: Sequence[Mapping[str, Any]], ids: Sequence[str], budget: ReadBudget, *, firestore_client: Any = None) -> list[dict]`

### `actions(uid: str, ids: Sequence[str], people_rows: Sequence[Mapping[str, Any]], prior_rows: Sequence[Mapping[str, Any]], budget: ReadBudget, *, member_ids: Sequence[str] = (), firestore_client: Any = None) -> list[dict]`

## Internal functions

### `_root(uid: str, firestore_client: Any = None) -> Any`

### `_query(query: Any, limit: int, budget: ReadBudget) -> list[dict[str, Any]]`

### `_get(ref: Any, budget: ReadBudget) -> dict[str, Any]`

### `_json(value: Any, uid: str, compressed: bool = False) -> Any`
