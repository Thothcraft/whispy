# `database.people`

<small>`database/people.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/people.py)</small>

Firestore People preferences, with explicit atomic generation fences.

## class `FirestorePeople`

### `__init__(self, space_id: str, *, firestore_client: Any = None, transaction: Any = None)`

### `set_pinned(self, person_id: str, pinned: bool, *, now: datetime | None = None, expected_revision: int | None = None, mutation_id: str | None = None) -> PersonEntity | None`

### `get_or_create_by_name(self, draft: PersonDraft, *, mutation_id: str | None = None) -> PersonEntity`

### `read_generation(self) -> GenerationFence | None`

**Internal methods**

### `_run(self, method: str, *args: Any, contention: bool = False, **kwargs: Any) -> Any`

### `_get_or_create_raw(self, draft: PersonDraft, *, mutation_id: str | None = None, project: bool = False) -> tuple[dict[str, Any], bool]`

## Functions

### `set_person_pinned(uid: str, person_id: str, pinned: bool, *, now: datetime | None = None, firestore_client: Any = None) -> PersonEntity | None`

### `get_or_create_person_by_name(uid: str, data: dict[str, Any], *, firestore_client: Any = None) -> PersonEntity`
