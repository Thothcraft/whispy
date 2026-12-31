# `utils.other.plane_routing`

<small>`utils/other/plane_routing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/plane_routing.py)</small>

Request bindings and the directory process cache supply IO-free plane routing.

Without a binding or cached directory route an owner uses Firestore. The environment override is
loaded once, like other process configuration, and is harness-only.

**`_TEST_CELL_UIDS`** = `_load_test_cell_uids()`


## Functions

### `plane_for(uid: str) -> Plane`

### `has_cell_plane() -> bool`

Cheap probe gate; no path parsing, hashing, labels, or directory IO.

### `plane_context(uid: str, plane: Plane) -> Iterator[None]`

`@contextmanager`

Bind an already-resolved route for this request and restore it on exit.

## Internal functions

### `_load_test_cell_uids() -> frozenset[str]`
