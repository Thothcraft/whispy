# `database.people_generation`

<small>`database/people_generation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/people_generation.py)</small>

Cross-request fence for raw People hints; every People mutation must bump it.

The counter and the People write commit atomically, even when the reader lever
is off. No transactional reads are needed: Increment composes with concurrent
writers. update_time also fences deletion/recreation of the metadata document.

## Functions

### `generation_ref(owner_ref: Any) -> Any`

### `bump_people_generation(writer: Any, person_ref: Any) -> None`

Stage alongside a People mutation in the SAME transaction/atomic batch.

### `read_people_generation(db_client: Any, uid: str) -> tuple | None`

One document read; unavailable/uninitialized metadata never authorizes reuse.

### `write_person(db_client: Any, person_ref: Any, operation: str, *args: Any, **kwargs: Any) -> None`

Convert a standalone mutation to an atomic People+generation commit.
