# `database.cells.adapters.folders`

<small>`database/cells/adapters/folders.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/adapters/folders.py)</small>

Cell-backed folders domain operations; writes use the shared cell flush.

**`_FOLDER_KEY`** = `'cell_folder_order_key(q_order)'`


## class `CellFolders(Repo)`

- **`domain`** = `'folders'`

### `entity(self, row)`

`@atomic`

### `list(self, *, limit: int | None = None, cursor: str | None = None) -> Page[FolderEntity]`

`@atomic`

### `get(self, folder_id: str) -> FolderEntity | None`

`@atomic`

### `create(self, draft: FolderCreate, *, mutation_id: str | None = None) -> FolderEntity`

`@atomic`

### `update(self, folder_id: str, patch: FolderUpdate, *, expected_revision: int | None = None, mutation_id: str | None = None) -> FolderEntity | None`

`@atomic`

### `get_by_category_mapping(self, category_mapping: str) -> FolderEntity | None`

`@atomic`

### `delete(self, folder_id: str, *, move_to_folder_id: str | None = None, expected_revision: int | None = None, mutation_id: str | None = None) -> bool`

`@atomic`

### `reorder(self, folder_ids: list[str], *, mutation_id: str | None = None) -> bool`

`@atomic`

### `initialize_system(self, *, mutation_id: str | None = None) -> list[FolderEntity]`

`@atomic`

### `conversations_in_folder(self, folder_id: str, *, limit: int = 100, offset: int = 0, include_discarded: bool = False) -> list[dict]`

`@atomic`

### `refresh_conversation_count(self, folder_id: str, *, expected_revision: int | None = None, mutation_id: str | None = None) -> int`

`@atomic`

### `move_conversation(self, conversation_id: str, folder_id: str | None, *, mutation_id: str | None = None) -> bool`

`@atomic`

### `bulk_move_conversations(self, conversation_ids: list[str], folder_id: str, *, mutation_id: str | None = None) -> int`

`@atomic`

**Internal methods**

### `_move(self, ids, folder_id, mutation_id, operation)`
