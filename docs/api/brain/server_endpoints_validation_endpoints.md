# `server.endpoints.validation_endpoints`

<small>`server/endpoints/validation_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/validation_endpoints.py)</small>

Data Validation Endpoints.

This module provides API endpoints for:
- Validating uploaded files against recognized types
- Validating metadata files
- Getting file statistics and type detection

## class `ValidateFileRequest(BaseModel)`

- **`file_id`** = `int`
- **`metadata`** = `Optional[Dict[str, Any]]`

## class `ValidateContentRequest(BaseModel)`

- **`content`** = `str`
- **`filename`** = `str`
- **`metadata`** = `Optional[Dict[str, Any]]`

## class `MetadataTemplateRequest(BaseModel)`

- **`file_type`** = `str`

## Functions

### `async list_file_types()`

`@router.get('/file-types', response_model=Dict[str, Any])`

List all recognized file types and their requirements.

### `async validate_file(request: ValidateFileRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/validate-file', response_model=Dict[str, Any])`

Validate an uploaded file against recognized types.

### `async detect_file_type(request: ValidateContentRequest, current_user: User = Depends(get_current_user))`

`@router.post('/detect-type', response_model=Dict[str, Any])`

Detect file type from content without full validation.

### `async validate_metadata(metadata: Dict[str, Any], file_type: str = Query(..., description='Expected file type'), current_user: User = Depends(get_current_user))`

`@router.post('/validate-metadata', response_model=Dict[str, Any])`

Validate a metadata object for a specific file type.

### `async get_metadata_template(file_type: str, current_user: User = Depends(get_current_user))`

`@router.get('/metadata-template/{file_type}', response_model=Dict[str, Any])`

Get a metadata template for a specific file type.

### `async get_file_statistics(file_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.get('/file-statistics/{file_id}', response_model=Dict[str, Any])`

Get detailed statistics for a file.

### `async batch_validate_files(file_ids: List[int], current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/batch-validate', response_model=Dict[str, Any])`

Validate multiple files at once.
