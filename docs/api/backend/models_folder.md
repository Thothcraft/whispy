# `models.folder`

<small>`models/folder.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/folder.py)</small>

## class `Folder(BaseModel)`

A folder for organizing conversations.

- **`id`** = `str`
- **`name`** = `str`
- **`description`** = `Optional[str]`
- **`color`** = `str`
- **`icon`** = `str`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`order`** = `int`
- **`is_default`** = `bool`
- **`is_system`** = `bool`
- **`category_mapping`** = `Optional[str]`
- **`conversation_count`** = `int`

## class `CreateFolderRequest(BaseModel)`

Request model for creating a new folder.

- **`name`** = `str`
- **`description`** = `Optional[str]`
- **`color`** = `Optional[str]`
- **`icon`** = `Optional[str]`

## class `UpdateFolderRequest(BaseModel)`

Request model for updating folder metadata.

- **`name`** = `Optional[str]`
- **`description`** = `Optional[str]`
- **`color`** = `Optional[str]`
- **`icon`** = `Optional[str]`
- **`order`** = `Optional[int]`

## class `MoveConversationRequest(BaseModel)`

Request model for moving a conversation to a folder.

- **`folder_id`** = `Optional[str]`

## class `BulkMoveConversationsRequest(BaseModel)`

Request model for moving multiple conversations to a folder.

- **`conversation_ids`** = `List[str]`

## class `ReorderFoldersRequest(BaseModel)`

Request model for reordering folders.

- **`folder_ids`** = `List[str]`

### `reject_duplicate_folder_ids(cls, folder_ids: List[str]) -> List[str]`

`@field_validator('folder_ids')` `@classmethod`

## class `FolderMutationResponse(BaseModel)`

Status response for folder mutation endpoints.

- **`status`** = `str`

## class `BulkMoveConversationsResponse(FolderMutationResponse)`

Response for bulk folder conversation moves.

- **`moved_count`** = `int`
