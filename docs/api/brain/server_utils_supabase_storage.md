# `server.utils.supabase_storage`

<small>`server/utils/supabase_storage.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/utils/supabase_storage.py)</small>

Supabase Storage utility for file management.

This module provides functions to upload, download, and manage files
in Supabase Storage instead of storing them in the database.

**`SUPABASE_URL`** = `os.getenv('SUPABASE_URL', '')`

**`SUPABASE_SERVICE_KEY`** = `os.getenv('SUPABASE_SERVICE_KEY', '')`

**`SUPABASE_ANON_KEY`** = `os.getenv('SUPABASE_ANON_KEY', '')`

**`BUCKET_FILES`** = `'files'`

**`BUCKET_MODELS`** = `'models'`


## Functions

### `get_supabase_headers(use_service_key: bool = True) -> Dict[str, str]`

Get headers for Supabase API requests.

### `get_storage_url() -> str`

Get the Supabase Storage API URL.

### `async ensure_bucket_exists(bucket_name: str) -> bool`

Ensure a storage bucket exists, create if not.

Args:
    bucket_name: Name of the bucket to create
    
Returns:
    True if bucket exists or was created successfully

### `async upload_file(bucket: str, path: str, content: bytes, content_type: str = 'application/octet-stream', upsert: bool = True) -> Tuple[bool, Optional[str]]`

Upload a file to Supabase Storage.

Args:
    bucket: Bucket name (e.g., 'files', 'models')
    path: Path within the bucket (e.g., 'user_123/file_456.csv')
    content: File content as bytes
    content_type: MIME type of the file
    upsert: If True, overwrite existing file
    
Returns:
    Tuple of (success, storage_path or error_message)

### `async download_file(bucket: str, path: str) -> Tuple[bool, Optional[bytes]]`

Download a file from Supabase Storage.

Args:
    bucket: Bucket name
    path: Path within the bucket
    
Returns:
    Tuple of (success, file_content or None)

### `async delete_file(bucket: str, path: str) -> bool`

Delete a file from Supabase Storage.

Args:
    bucket: Bucket name
    path: Path within the bucket
    
Returns:
    True if deleted successfully

### `get_signed_url(bucket: str, path: str, expires_in: int = 3600) -> Optional[str]`

Get a signed URL for temporary file access.

Args:
    bucket: Bucket name
    path: Path within the bucket
    expires_in: URL expiration time in seconds (default 1 hour)
    
Returns:
    Signed URL or None if failed

### `generate_storage_path(user_id: int, file_id: int, filename: str) -> str`

Generate a storage path for a file.

Args:
    user_id: User ID
    file_id: File ID
    filename: Original filename
    
Returns:
    Storage path like 'user_123/file_456/original_name.csv'

### `generate_model_storage_path(user_id: int, model_id: int, model_name: str) -> str`

Generate a storage path for a trained model.

Args:
    user_id: User ID
    model_id: Model ID
    model_name: Model name
    
Returns:
    Storage path like 'user_123/model_456/model_name.pt'

### `is_storage_configured() -> bool`

Check if Supabase Storage is properly configured.

### `upload_file_sync(bucket: str, path: str, content: bytes, content_type: str = 'application/octet-stream', upsert: bool = True) -> Tuple[bool, Optional[str]]`

Synchronous version of upload_file.

### `download_file_sync(bucket: str, path: str, client: Optional[httpx.Client] = None) -> Tuple[bool, Optional[bytes]]`

Synchronous version of download_file.
