# `server.endpoints.folders`

<small>`server/endpoints/folders.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/folders.py)</small>

Folder management endpoints for file organization.

This module provides endpoints for:
- Creating, listing, updating, and deleting folders
- Moving files between folders
- Uploading entire folders with queued file processing
- Adding folders to datasets

## class `FolderCreate(BaseModel)`

- **`name`** = `str`
- **`parent_id`** = `Optional[int]`
- **`description`** = `Optional[str]`

## class `FolderUpdate(BaseModel)`

- **`name`** = `Optional[str]`
- **`parent_id`** = `Optional[int]`
- **`description`** = `Optional[str]`

## class `FolderResponse(BaseModel)`

- **`id`** = `int`
- **`name`** = `str`
- **`parent_id`** = `Optional[int]`
- **`path`** = `str`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`file_count`** = `int`
- **`subfolder_count`** = `int`
- **`size_bytes`** = `int`
- **`description`** = `Optional[str]`

## class `FileMoveRequest(BaseModel)`

- **`file_id`** = `int`
- **`folder_id`** = `Optional[int]`

## class `FolderUploadFile(BaseModel)`

- **`filename`** = `str`
- **`content`** = `str`
- **`relative_path`** = `str`

## class `FolderUploadRequest(BaseModel)`

- **`folder_name`** = `str`
- **`files`** = `List[FolderUploadFile]`
- **`parent_id`** = `Optional[int]`
- **`use_folder_name_as_label`** = `bool`

## class `AddFolderToDatasetRequest(BaseModel)`

- **`folder_id`** = `int`
- **`dataset_id`** = `int`
- **`label`** = `Optional[str]`

## class `FolderUploadStatus(BaseModel)`

Status of a folder upload operation.

- **`upload_id`** = `str`
- **`folder_id`** = `int`
- **`folder_name`** = `str`
- **`total_files`** = `int`
- **`processed_files`** = `int`
- **`successful_files`** = `int`
- **`failed_files`** = `int`
- **`status`** = `str`
- **`errors`** = `List[str]`

## Functions

### `build_folder_path(db: Session, folder_id: int) -> str`

Build full path for a folder by traversing parent chain.

### `get_folder_stats(db: Session, folder_id: int) -> Dict[str, int]`

Get file count, subfolder count, and total size for a folder.

### `async create_folder(folder: FolderCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> FolderResponse`

`@router.post('', response_model=FolderResponse)` `@router.post('/', response_model=FolderResponse)`

Create a new folder.

### `async list_folders(parent_id: Optional[int] = Query(None, description='Filter by parent folder (use -1 for root)'), all: bool = Query(False, description='Get all folders without parent filtering'), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> List[FolderResponse]`

`@router.get('', response_model=List[FolderResponse])` `@router.get('/', response_model=List[FolderResponse])`

List folders for the current user.

### `async get_folder(folder_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> FolderResponse`

`@router.get('/{folder_id}', response_model=FolderResponse)`

Get folder details.

### `async get_folder_files(folder_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{folder_id}/files')`

Get files in a folder.

### `async update_folder(folder_id: int, folder_update: FolderUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> FolderResponse`

`@router.put('/{folder_id}', response_model=FolderResponse)`

Update folder details.

### `async delete_folder(folder_id: int, force: bool = Query(False, description='Force delete even if folder has contents'), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/{folder_id}')`

Delete a folder.

### `async move_file_to_folder(request: FileMoveRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/move-file')`

Move a file to a folder.

### `async upload_folder(request: FolderUploadRequest, background_tasks: BackgroundTasks, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/upload-folder')`

Upload an entire folder with all its files.

Files are processed in a queue. Each file gets:
- Auto-detected file type
- Metadata created with folder name as label
- Stored in the created folder

Args:
    request: Folder upload request with folder name and files
    
Returns:
    Upload status with folder_id and upload_id for tracking

### `async process_folder_files(upload_id: str, folder_id: int, folder_name: str, files: List[FolderUploadFile], user_id: int, use_folder_name_as_label: bool)`

Background task to process folder files one by one.

### `async get_upload_status(upload_id: str, current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/upload-status/{upload_id}')`

Get the status of a folder upload operation.

### `async add_folder_to_dataset(request: AddFolderToDatasetRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/add-to-dataset')`

Add all files from a folder to a dataset.

Each file in the folder is added to the dataset with:
- Label from folder name (or custom label if provided)
- File's existing labels are preserved

Args:
    request: Folder ID, Dataset ID, and optional label
    
Returns:
    Number of files added to dataset
