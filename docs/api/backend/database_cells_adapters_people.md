# `database.cells.adapters.people`

<small>`database/cells/adapters/people.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/adapters/people.py)</small>

Cell-backed people domain operations; writes use the shared cell flush.

## class `CellPeople(Repo)`

- **`domain`** = `'people'`

### `set_pinned(self, person_id: str, pinned: bool, *, now: datetime | None = None, expected_revision: int | None = None, mutation_id: str | None = None) -> PersonEntity | None`

`@atomic`

### `get_or_create_by_name(self, draft: PersonDraft, *, mutation_id: str | None = None) -> PersonEntity`

`@atomic`

### `read_generation(self) -> GenerationFence | None`

`@atomic`

**Internal methods**

### `_project(person: dict) -> dict`

`@staticmethod`
