# `database.import_jobs`

<small>`database/import_jobs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/import_jobs.py)</small>

**`_CANCELLED`** = `'cancelled'`

**`IMPORT_JOB_PROGRESS_FIELDS`** = `frozenset({'processed_files', 'conversations_created', 'conversations_skipped'})`


## Functions

### `create_import_job(job_data: Dict[str, Any]) -> str`

Create a new import job in Firestore.

### `update_import_job(job_id: str, updates: Dict[str, Any]) -> None`

Update an existing import job.

### `update_import_job_unless_cancelled(job_id: str, updates: Dict[str, Any]) -> bool`

Apply ``updates`` unless the job was cancelled or deleted; whether they were applied.

The status is read and the update written in one transaction, so a cancel the
user makes while a worker writes cannot be overwritten by it.

### `cancel_import_job_if_active(job_id: str, *, firestore_client: Any = None) -> bool`

Cancel only a pending or processing job, in the transaction that reads its status.

### `update_import_job_progress(job_id: str, progress: Dict[str, Any]) -> bool`

Write progress counters to a job that still exists, whatever its status; whether they were written.

For a worker that stops on a cancel: it records the counts it reached, while
``status`` and every other field stay as the cancel left them. Only
``IMPORT_JOB_PROGRESS_FIELDS`` may be written, and a deleted job is not recreated.

### `get_import_job(job_id: str) -> Optional[Dict[str, Any]]`

Get a single import job by ID.

### `get_import_jobs(uid: str, limit: int = 50) -> List[Dict[str, Any]]`

Get all import jobs for a user, ordered by created_at descending.

### `delete_import_job(job_id: str) -> None`

Delete an import job.
