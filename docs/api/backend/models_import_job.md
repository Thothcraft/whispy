# `models.import_job`

<small>`models/import_job.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/import_job.py)</small>

## class `ImportJobStatus(str, Enum)`

- **`pending`** = `'pending'`
- **`processing`** = `'processing'`
- **`completed`** = `'completed'`
- **`failed`** = `'failed'`
- **`cancelled`** = `'cancelled'`

## class `ImportSourceType(str, Enum)`

- **`limitless`** = `'limitless'`
- **`transcript_files`** = `'transcript_files'`

## class `ImportJob(BaseModel)`

- **`id`** = `str`
- **`uid`** = `str`
- **`status`** = `ImportJobStatus`
- **`source_type`** = `ImportSourceType`
- **`total_files`** = `int`
- **`processed_files`** = `int`
- **`conversations_created`** = `int`
- **`conversations_skipped`** = `int`
- **`created_at`** = `datetime`
- **`started_at`** = `Optional[datetime]`
- **`completed_at`** = `Optional[datetime]`
- **`error`** = `Optional[str]`

### `model_dump(self, **kwargs)`

## class `ImportJobResponse(BaseModel)`

- **`job_id`** = `str`
- **`status`** = `ImportJobStatus`
- **`source_type`** = `Optional[ImportSourceType]`
- **`total_files`** = `Optional[int]`
- **`processed_files`** = `Optional[int]`
- **`conversations_created`** = `Optional[int]`
- **`conversations_skipped`** = `Optional[int]`
- **`created_at`** = `Optional[str]`
- **`error`** = `Optional[str]`
