# `routers.folders`

<small>`routers/folders.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/folders.py)</small>

## Functions

### `get_folders(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/folders', response_model=List[Folder], tags=['folders'])`

Get all folders for the current user.
Initializes system folders if this is the first access.

### `create_folder(request: CreateFolderRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/folders', response_model=Folder, tags=['folders'])`

Create a new custom folder.

### `get_folder(folder_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/folders/{folder_id}', response_model=Folder, tags=['folders'])`

Get a specific folder by ID.

### `update_folder(folder_id: str, request: UpdateFolderRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/folders/{folder_id}', response_model=Folder, tags=['folders'])`

Update folder metadata (name, description, color, icon, order).

### `delete_folder(folder_id: str, move_to_folder_id: Optional[str] = Query(None, description="Target folder for conversations (defaults to 'Other')"), uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/folders/{folder_id}', status_code=204, tags=['folders'])`

Delete a folder and move its conversations to another folder.

### `reorder_folders(request: ReorderFoldersRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/folders/reorder', response_model=FolderMutationResponse, tags=['folders'])`

Reorder folders by providing an ordered list of folder IDs.

### `get_folder_conversations(folder_id: str, limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), include_discarded: bool = Query(False), uid: str = Depends(auth.get_current_user_uid)) -> List[Conversation]`

`@router.get('/v1/folders/{folder_id}/conversations', response_model=List[Conversation], tags=['folders'])`

Get all conversations in a folder with pagination.

### `move_conversation_to_folder(conversation_id: str, request: MoveConversationRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/folder', response_model=ConversationMutationResponse, tags=['folders'])`

Move a conversation to a different folder.

### `bulk_move_conversations(folder_id: str, request: BulkMoveConversationsRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/folders/{folder_id}/conversations/bulk-move', response_model=BulkMoveConversationsResponse, tags=['folders'])`

Move multiple conversations to a folder.
