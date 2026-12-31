# `database.folders`

<small>`database/folders.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/folders.py)</small>

Firestore folder adapter. Module functions are the typed application surface.

## class `FirestoreFolders`

Legacy documents read as revision 1 until stamped.

Blind metadata writes increment by 2: Firestore initializes an absent numeric
field from zero, so Increment(1) would reuse the legacy token 1. Revisions
are opaque monotonic CAS tokens, not an operation count. Read/CAS writes
increment by 1 once a stored revision exists.

### `__init__(self, space_id: str, *, firestore_client: Any = None, transaction: Any = None)`

### `ref(self) -> Any`

`@property`

### `list(self, *, limit: int | None = None, cursor: str | None = None) -> Page[FolderEntity]`

### `get(self, folder_id: str) -> FolderEntity | None`

### `create(self, draft: FolderCreate, *, mutation_id: str | None = None) -> FolderEntity`

### `update(self, folder_id: str, patch: FolderUpdate, *, expected_revision: int | None = None, mutation_id: str | None = None) -> FolderEntity | None`

### `get_by_category_mapping(self, category_mapping: str) -> FolderEntity | None`

### `delete(self, folder_id: str, *, move_to_folder_id: str | None = None, expected_revision: int | None = None, mutation_id: str | None = None) -> bool`

### `reorder(self, folder_ids: list[str], *, mutation_id: str | None = None) -> bool`

### `initialize_system(self, *, mutation_id: str | None = None) -> list[FolderEntity]`

### `conversations_in_folder(self, folder_id: str, *, limit: int = 100, offset: int = 0, include_discarded: bool = False) -> list[dict]`

### `refresh_conversation_count(self, folder_id: str, *, expected_revision: int | None = None, mutation_id: str | None = None) -> int`

### `move_conversation(self, conversation_id: str, folder_id: str | None, *, mutation_id: str | None = None) -> bool`

### `bulk_move_conversations(self, conversation_ids: list[str], folder_id: str, *, mutation_id: str | None = None) -> int`

**Internal methods**

### `_read(self, ref: Any) -> Any`

### `_stream(self, query: Any) -> Iterable[Any]`

### `_write(self, operation: str, ref: Any, *args: Any) -> None`

### `_atomic(self, method: str, *args: Any, **kwargs: Any) -> Any`

### `_entity(data: dict[str, Any], entity_id: str) -> FolderEntity`

`@staticmethod`

### `_count(self, folder_id: str) -> int`

### `_move_many(self, ids: list[str], target: str | None, mutation_id: str | None, operation: str) -> int`

## Functions

### `port_mutation_digest(entity: str, operation: str, data: Any) -> str`

### `read_port_mutation(owner: Any, transaction: Any, mutation_id: str | None, digest: str) -> dict[str, Any] | None`

### `write_port_mutation(owner: Any, transaction: Any, mutation_id: str | None, digest: str, entity: str, entity_id: str, **extra: Any) -> None`

### `check_port_revision(space_id: str, entity: str, entity_id: str, data: dict[str, Any], expected: int | None) -> int`

### `get_folders(uid: str, *, firestore_client: Any = None) -> list[FolderEntity]`

### `get_folder(uid: str, folder_id: str, *, firestore_client: Any = None) -> FolderEntity | None`

### `create_folder(uid: str, name: str, description: str | None = None, color: str | None = None, icon: str | None = None, *, firestore_client: Any = None) -> FolderEntity`

### `update_folder(uid: str, folder_id: str, update_data: FolderUpdate, *, firestore_client: Any = None) -> FolderEntity | None`

### `delete_folder(uid: str, folder_id: str, move_to_folder_id: str | None = None, *, firestore_client: Any = None) -> bool`

### `reorder_folders(uid: str, folder_ids: list[str], *, firestore_client: Any = None) -> bool`

### `initialize_system_folders(uid: str, *, firestore_client: Any = None) -> list[FolderEntity]`

### `get_conversations_in_folder(uid: str, folder_id: str, limit: int = 100, offset: int = 0, include_discarded: bool = False, *, firestore_client: Any = None) -> list[dict]`

### `move_conversation_to_folder(uid: str, conversation_id: str, folder_id: str | None, *, firestore_client: Any = None) -> bool`

### `bulk_move_conversations_to_folder(uid: str, conversation_ids: list[str], folder_id: str, *, firestore_client: Any = None) -> int`

### `update_folder_conversation_count(uid: str, folder_id: str, *, firestore_client: Any = None) -> int`

### `get_folder_by_category_mapping(uid: str, category_mapping: str, *, firestore_client: Any = None) -> FolderEntity | None`

## Internal functions

### `_typed_doc(doc: Any) -> Dict[str, Any]`

### `_order_key(value: Any) -> tuple`

### `_rehome_folder_conversations(client: Any, references: List[Any], source_folder_id: str, target_folder_id: Optional[str]) -> None`

Keep the established 450-document membership fence and retry choreography.
