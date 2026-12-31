# `database.ports.folders`

<small>`database/ports/folders.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/ports/folders.py)</small>

Folder entities and operations; wire validation belongs to the routers.

## class `FolderEntity(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`id`** = `str`
- **`name`** = `str`
- **`description`** = `str | None`
- **`color`** = `str`
- **`icon`** = `str`
- **`created_at`** = `datetime | None`
- **`updated_at`** = `datetime | None`
- **`order`** = `int`
- **`is_default`** = `bool`
- **`is_system`** = `bool`
- **`category_mapping`** = `str | None`
- **`conversation_count`** = `int`
- **`revision`** = `int`

## class `FolderCreate(BaseModel)`

- **`name`** = `str`
- **`description`** = `str | None`
- **`color`** = `str | None`
- **`icon`** = `str | None`

## class `FolderUpdate(BaseModel)`

- **`name`** = `str | None`
- **`description`** = `str | None`
- **`color`** = `str | None`
- **`icon`** = `str | None`
- **`order`** = `int | None`

## class `FoldersTx(Protocol)`

### `create(self, draft: FolderCreate, *, mutation_id: str | None = None) -> FolderEntity`

### `update(self, folder_id: str, patch: FolderUpdate, *, expected_revision: int | None = None, mutation_id: str | None = None) -> FolderEntity | None`

### `delete(self, folder_id: str, *, move_to_folder_id: str | None = None, expected_revision: int | None = None, mutation_id: str | None = None) -> bool`

### `reorder(self, folder_ids: list[str], *, mutation_id: str | None = None) -> bool`

### `initialize_system(self, *, mutation_id: str | None = None) -> list[FolderEntity]`

### `refresh_conversation_count(self, folder_id: str, *, expected_revision: int | None = None, mutation_id: str | None = None) -> int`

### `move_conversation(self, conversation_id: str, folder_id: str | None, *, mutation_id: str | None = None) -> bool`

### `bulk_move_conversations(self, conversation_ids: list[str], folder_id: str, *, mutation_id: str | None = None) -> int`

## class `FoldersRepo(FoldersTx, Protocol)`

### `list(self, *, limit: int | None = None, cursor: str | None = None) -> Page[FolderEntity]`

### `get(self, folder_id: str) -> FolderEntity | None`

### `get_by_category_mapping(self, category_mapping: str) -> FolderEntity | None`

### `conversations_in_folder(self, folder_id: str, *, limit: int = 100, offset: int = 0, include_discarded: bool = False) -> list[dict]`

## Functions

### `resolve_category_folder_id(category: Optional[str], user_folders: List[FolderEntity]) -> Optional[str]`

Folder id of the system folder that owns a conversation's category.

Every meaningful conversation category folds onto one of the three system buckets via
``CATEGORY_TO_FOLDER_MAPPING``; this returns the user's folder for that bucket so AI
folder assignment can fall back to the category-aligned folder instead of the
catch-all default when the model is unsure (issue #4043). Returns None for the
catch-all ``other`` category (so genuinely uncertain conversations stay in the default
folder rather than Personal), when the category is unknown, or when the user has no
folder for that bucket (e.g. they deleted a system folder).
