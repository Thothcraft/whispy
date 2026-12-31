# `server.endpoints.resumable_upload`

<small>`server/endpoints/resumable_upload.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/resumable_upload.py)</small>

Resumable upload endpoints for large files.

## class `UploadInitRequest(BaseModel)`

- **`filename`** = `str`
- **`total_size`** = `int`
- **`chunk_size`** = `int`
- **`file_hash`** = `Optional[str]`
- **`content_type`** = `Optional[str]`

## class `UploadInitResponse(BaseModel)`

- **`success`** = `bool`
- **`upload_id`** = `str`
- **`chunk_size`** = `int`
- **`total_chunks`** = `int`
- **`uploaded_chunks`** = `list[int]`
- **`expires_at`** = `datetime`

## class `ChunkUploadResponse(BaseModel)`

- **`success`** = `bool`
- **`chunk_number`** = `int`
- **`uploaded_chunks`** = `list[int]`
- **`remaining_chunks`** = `int`

## class `UploadCompleteResponse(BaseModel)`

- **`success`** = `bool`
- **`file_id`** = `int`
- **`filename`** = `str`
- **`size`** = `int`
- **`upload_url`** = `str`

## Functions

### `generate_upload_id(user_id: int, filename: str) -> str`

Generate unique upload ID.

### `cleanup_expired_sessions()`

Remove expired upload sessions.

### `async init_resumable_upload(request: UploadInitRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> UploadInitResponse`

`@router.post('/init', response_model=UploadInitResponse)`

Initialize a resumable upload session.

Args:
    request: Upload initialization parameters

Returns:
    Upload session information

### `async get_upload_status(upload_id: str, current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/status/{upload_id}')`

Get upload session status.

Args:
    upload_id: Upload session identifier
    
Returns:
    Current upload status

### `async upload_chunk(upload_id: str, chunk_number: int = Query(..., ge=0), chunk_hash: str = Query(..., description='SHA-256 hash of chunk data'), chunk: UploadFile = FastAPIFile(...), current_user: User = Depends(get_current_user)) -> ChunkUploadResponse`

`@router.post('/chunk/{upload_id}', response_model=ChunkUploadResponse)`

Upload a chunk of data.

Args:
    upload_id: Upload session identifier
    chunk_number: Zero-based chunk index
    chunk_hash: SHA-256 hash of chunk data
    chunk: Chunk data
    
Returns:
    Upload progress after this chunk

### `async complete_upload(upload_id: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> UploadCompleteResponse`

`@router.post('/complete/{upload_id}', response_model=UploadCompleteResponse)`

Complete the resumable upload and assemble the file.

Args:
    upload_id: Upload session identifier
    
Returns:
    Completed file information

### `async cancel_upload(upload_id: str, current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.delete('/cancel/{upload_id}')`

Cancel an upload session and clean up temporary files.

Args:
    upload_id: Upload session identifier
    
Returns:
    Cancellation confirmation
