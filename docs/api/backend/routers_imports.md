# `routers.imports`

<small>`routers/imports.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/imports.py)</small>

Import endpoints for importing data from external sources.

**`TEMP_DIR`** = `'_temp'`


## class `DeleteLimitlessConversationsResponse(BaseModel)`

- **`deleted_count`** = `int`
- **`message`** = `str`

## class `DeleteImportJobResponse(BaseModel)`

- **`status`** = `str`
- **`job_id`** = `str`

## Functions

### `async import_limitless_data(file: UploadFile = File(...), language: str = 'en', uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/import/limitless', response_model=ImportJobResponse, tags=['import'])` `@max_part_size(IMPORT_MAX_PART_SIZE)`

Start a Limitless data import from a ZIP file export.

The import runs in the background. Use GET /v1/import/jobs/{job_id} to check status.

Args:
    file: ZIP file containing Limitless data export
    language: Language code for conversation processing (default: 'en')

Returns:
    ImportJobResponse with job_id and initial status

### `async import_transcript_files(file: UploadFile = File(...), language: str = 'en', tz: str = 'UTC', origin: str = 'other', uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'import:upload', fail_closed=True)))`

`@router.post('/v1/import/transcripts', response_model=ImportJobResponse, tags=['import'])` `@max_part_size(IMPORT_MAX_PART_SIZE)` `@multipart_limits(single_file_limits(IMPORT_MAX_PART_SIZE))`

Start importing transcripts exported from other tools.

Accepts one ``.srt``, ``.vtt`` or ``.txt`` transcript, or a ``.zip`` of them. Each
transcript becomes a completed conversation (no AI processing); re-importing the
same file is skipped. ``tz`` reads dates in file names, and ``origin`` is ``plaud``
or ``other``. Poll GET /v1/import/jobs/{job_id} for progress.

### `get_import_jobs(uid: str = Depends(auth.get_current_user_uid), limit: int = 50) -> List[ImportJobResponse]`

`@router.get('/v1/import/jobs', response_model=List[ImportJobResponse], tags=['import'])`

Get all import jobs for the current user.

Returns:
    List of import jobs ordered by creation date (newest first)

### `get_import_job_status(job_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/import/jobs/{job_id}', response_model=ImportJobResponse, tags=['import'])`

Get the status of a specific import job.

Args:
    job_id: The import job ID

Returns:
    ImportJobResponse with current job status and progress

### `cancel_import_job(job_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/import/jobs/{job_id}/cancel', response_model=ImportJobResponse, tags=['import'])`

Cancel a pending or processing import job.

### `delete_import_job(job_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/import/jobs/{job_id}', response_model=DeleteImportJobResponse, tags=['import'])`

Delete a finished (completed, failed, or cancelled) import job.

### `delete_limitless_conversations(uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/import/limitless/conversations', response_model=DeleteLimitlessConversationsResponse, tags=['import'])`

Delete all conversations imported from Limitless.

Returns:
    Number of deleted conversations

## Internal functions

### `_job_source_type(job: dict) -> Optional[ImportSourceType]`

The importer that created a stored job; unknown or missing values stay unset.

### `_discard_staged_upload(upload_path: str) -> None`

### `_release_admitted_upload(uid: str, reservation: str) -> None`

Return a monthly upload slot when the request never starts an import.

Redis errors stay in the log and the slot remains spent: a lost release must
not let the handler look successful.

### `_abandon_transcript_import(job_id: str, upload_path: str, error: str) -> None`

Fail a job whose upload will never reach the worker, so it is not left pending, and drop the file.

The file goes even when the job update raises.
