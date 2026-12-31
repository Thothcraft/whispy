# `database.ports.people`

<small>`database/ports/people.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/ports/people.py)</small>

Typed People preference operations; heterogeneous learning fields pass through.

## class `PersonEntity(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`id`** = `str`
- **`name`** = `str`
- **`pinned`** = `bool | None`
- **`pinned_at`** = `datetime | None`
- **`is_dismissed`** = `bool | None`
- **`is_user_created`** = `bool | None`
- **`updated_at`** = `datetime | None`
- **`revision`** = `int`

## class `PersonDraft(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`id`** = `str`
- **`name`** = `str`

## class `GenerationFence(BaseModel)`

- **`value`** = `int`
- **`token`** = `str`

## class `PeopleTx(Protocol)`

### `set_pinned(self, person_id: str, pinned: bool, *, now: datetime | None = None, expected_revision: int | None = None, mutation_id: str | None = None) -> PersonEntity | None`

### `get_or_create_by_name(self, draft: PersonDraft, *, mutation_id: str | None = None) -> PersonEntity`

### `read_generation(self) -> GenerationFence | None`

## class `PeopleRepo(PeopleTx, Protocol)`
