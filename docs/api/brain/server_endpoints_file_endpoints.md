# `server.endpoints.file_endpoints`

<small>`server/endpoints/file_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/file_endpoints.py)</small>

File management endpoints.

**`SIMPLE_UPLOAD_MAX_BYTES`** = `int(os.getenv('SIMPLE_UPLOAD_MAX_BYTES', str(250 * 1024 * 1024)))`

**`CONTAINER_CACHE_MAX_BYTES`** = `int(os.getenv('CONTAINER_CACHE_MAX_BYTES', str(128 * 1024 * 1024)))`

**`CONTAINER_CACHE_TTL_SECONDS`** = `int(os.getenv('CONTAINER_CACHE_TTL_SECONDS', '120'))`


## class `_StreamingZipWriter` *(internal)*

A non-seekable zip target that applies backpressure to the producer.

### `__init__(self, chunks: 'queue.Queue[object]', cancelled: threading.Event)`

### `write(self, data: bytes) -> int`

### `flush(self) -> None`

## class `FileMetadataRequest(BaseModel)`

Request model for updating file metadata.

- **`labels`** = `Optional[List[str]]`
- **`primary_label`** = `Optional[str]`
- **`description`** = `Optional[str]`
- **`subject_id`** = `Optional[str]`
- **`environment`** = `Optional[str]`
- **`activity`** = `Optional[str]`

## Functions

### `async list_files(limit: int = Query(50, ge=1, le=200, description='Maximum number of files to return'), offset: int = Query(0, ge=0, description='Number of files to skip'), device_id: Optional[str] = Query(None, description='Filter by source device'), content_type: Optional[str] = Query(None, description='Filter by content type'), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/files', response_model=Dict[str, Any], status_code=status.HTTP_200_OK)`

List files uploaded to cloud storage.

Purpose: Retrieve paginated list of user's uploaded files, optionally filtered by device

Args:
    limit: Maximum number of files to return (1-200)
    offset: Number of files to skip
    device_id: Optional filter by source device
    content_type: Optional filter by content type
    
Returns:
    Dict containing files array, count, and pagination info

### `async upload_file_simple(request: FileUploadSimpleRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db), fastapi_request: Request = None) -> Dict[str, Any]`

`@router.post('/upload', response_model=FileUploadResponse)`

Upload a file with simplified interface.

Purpose: Store files uploaded from devices or applications

Args:
    request: File upload request with filename, content, and metadata
    
Returns:
    FileUploadResponse: Upload confirmation with file_id and size

### `async upload_file_multipart(file: UploadFile = FastAPIFile(...), device_id: Optional[str] = Form(None), labels: Optional[str] = Form(None), folder_id: Optional[int] = Form(None), relative_path: Optional[str] = Form(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db), fastapi_request: Request = None) -> Dict[str, Any]`

`@router.post('/upload-multipart', response_model=FileUploadResponse)`

Upload a file using multipart form data.

Purpose: Store files uploaded from web browser with progress support

Args:
    file: The uploaded file (multipart form data)
    device_id: Optional device identifier
    labels: Optional JSON array of labels for the file
    folder_id: Optional folder ID to place the file in
    relative_path: Optional relative path within folder
    
Returns:
    FileUploadResponse: Upload confirmation with file_id and size

### `async download_minute_bundle(minute: str, device_id: Optional[str] = Query(None, description='Optional source device UUID'), current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/minute/{minute}/download')`

Download all cloud files for a minute as one zip archive.

### `async download_minute_bundles(payload: Dict[str, Any] = Body(default={}), current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/minutes/download')`

Download multiple selected cloud minutes in one ZIP archive.

### `async delete_minute_bundles(payload: Dict[str, Any] = Body(default={}), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/minutes/delete')`

Delete selected or all uploaded capture minutes for one owned device.

### `async list_minute_assets(minute: str, device_id: Optional[str] = Query(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/minute/{minute}/assets')`

Return cloud file IDs used by the capture viewer.

### `async get_minute_container_metadata(minute: str, device_id: Optional[str] = Query(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/minute/{minute}/container/metadata')`

Read safe JSON metadata without exposing NumPy pickle loading.

### `async get_minute_container_camera_frame(minute: str, second_index: int, device_id: Optional[str] = Query(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/minute/{minute}/container/camera/{second_index}')`

### `async get_minute_container_csi(minute: str, second_index: Optional[int] = Query(None, ge=0, le=3599), limit: int = Query(2400, ge=1, le=10000), device_id: Optional[str] = Query(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/minute/{minute}/container/csi')`

### `async get_minute_container_sense(minute: str, second_index: Optional[int] = Query(None, ge=0, le=3599), limit: int = Query(3600, ge=1, le=20000), device_id: Optional[str] = Query(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/minute/{minute}/container/sense')`

### `async get_minute_container_sensor_window(minute: str, sensor: str, t0: Optional[float] = Query(None), t1: Optional[float] = Query(None), device_id: Optional[str] = Query(None), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/minute/{minute}/container/sensor/{sensor}')`

Slice a sensor's resampled fixed-Hz grid to a time window.

``t0``/``t1`` are seconds offset into the minute (preferred) or absolute
unix-ns. Powers the per-minute time-scrubber + per-sensor panels.

### `async download_file_simple(file_id: int, download: bool = Query(True, description='Whether to download as attachment'), current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/{file_id}')`

Download a file by its ID.

Purpose: Retrieve file content for download or viewing

Args:
    file_id: The unique file identifier
    download: Whether to force download (vs inline viewing)
    
Returns:
    File content with appropriate headers

### `async get_file_sample(file_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{file_id}/sample')`

Get sample preview data for a file.

Purpose: Retrieve quick preview data for preprocessing and training UI

Args:
    file_id: The unique file identifier
    
Returns:
    Dict containing sample content, data type, and format info

### `async delete_file_simple(file_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.delete('/{file_id}')`

Delete a file by its ID.

Purpose: Remove a file from storage

Args:
    file_id: The unique file identifier
    
Returns:
    Dict containing deletion confirmation

### `async check_file_on_cloud(device_id: str, filename: str, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/check/{device_id}/{filename}')`

Check if a specific file from a device exists on cloud.

Purpose: Check cloud availability before downloading from device

Args:
    device_id: The device identifier
    filename: The original filename to check
    
Returns:
    Dict containing on_cloud status and file_id if available

### `async get_file_info(file_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{file_id}/info')`

Get file information without downloading content.

Purpose: Retrieve file metadata and information

Args:
    file_id: The unique file identifier
    
Returns:
    Dict containing file metadata

### `async upload_file_from_device(device_file_id: int = Query(..., description='ID of the DeviceFile record'), current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/upload-from-device')`

Upload a file from a device to cloud storage.

This endpoint fetches the file content from the Thoth device and stores it in the cloud.
The device must be online and reachable.

Args:
    device_file_id: The ID of the DeviceFile record to upload
    
Returns:
    Dict with success status and cloud file ID

### `async get_file_metadata(file_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/{file_id}/metadata')`

Get metadata for a file including auto-detected type and user labels.

Returns both auto-detected metadata (file type, statistics) and user-provided
metadata (labels, description, etc.).

Args:
    file_id: The file ID
    
Returns:
    Dict containing file metadata

### `async update_file_metadata(file_id: int, request: FileMetadataRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.put('/{file_id}/metadata')`

Update user-provided metadata for a file.

Allows users to add labels, description, and other metadata to files.
Labels can be used when adding files to datasets.

Args:
    file_id: The file ID
    request: Metadata update request
    
Returns:
    Dict containing updated metadata

### `async detect_file_type_endpoint(file_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/{file_id}/detect-type')`

Detect and return the file type based on content analysis.

Uses extension + first-line content analysis to determine file type.
CSI files are identified by their specific header format.
General CSV files have columns treated as time-dependent features.

Args:
    file_id: The file ID
    
Returns:
    Dict containing detection results

## Internal functions

### `_original_filename(stored_filename: str) -> str`

### `_generate_file_sample(content: bytes, filename: str, max_lines: int = 64)`

Return (sample_text, data_type): the first lines of a text file.

Replaces the removed server.ml_training preview helper. Binary files
return (None, detected_type).

### `_get_file_sample_info(content: bytes, filename: str) -> Dict[str, Any]`

Minimal sample metadata (line/byte counts) for preview responses.

### `_file_content(file_record: File, storage_client = None) -> Optional[bytes]`

### `_container_content(file_record: File) -> Optional[bytes]`

Cache immutable container bytes briefly across metadata/frame requests.

### `_stream_zip(entries: list[tuple[int, str]], record_loader: Optional[Callable[[int], Optional[File]]] = None) -> Iterator[bytes]`

Build a ZIP concurrently so clients receive data as files are fetched.

### `_device_file_for_upload(db: Session, device: Optional[Device], upload_filename: str) -> Optional[DeviceFile]`

Find the DeviceFile row matching a sanitized uploaded minute filename.

### `_minute_container_record(minute: str, device_id: Optional[str], user_id: int, db: Session) -> File`
