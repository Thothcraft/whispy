# `models.sync_job_status`

<small>`models/sync_job_status.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/sync_job_status.py)</small>

Client-visible sync job response shapes shared by both dispatch protocols.

## class `SyncLocalFilesResultResponse(BaseModel)`

- **`new_memories`** = `list[str]`
- **`updated_memories`** = `list[str]`
- **`failed_segments`** = `int`
- **`total_segments`** = `int`
- **`errors`** = `list[str]`
- **`held_audio`** = `bool | None`

## class `SyncJobStartResponse(BaseModel)`

- **`job_id`** = `str`
- **`status`** = `str`
- **`total_files`** = `int`
- **`total_segments`** = `int`
- **`poll_after_ms`** = `int`
- **`lane`** = `str`

## class `SyncJobStatusResponse(BaseModel)`

- **`job_id`** = `str`
- **`status`** = `str`
- **`total_files`** = `int`
- **`total_segments`** = `int`
- **`processed_segments`** = `int`
- **`successful_segments`** = `int`
- **`failed_segments`** = `int`
- **`result`** = `SyncLocalFilesResultResponse | None`
- **`error`** = `str | None`
- **`lane`** = `str`
- **`reason_code`** = `str | None`
- **`retry_after`** = `int | None`
- **`recording_age_seconds`** = `int | None`
- **`poll_after_ms`** = `int | None`

## class `SyncCaptureManifestFile(BaseModel)`

- **`name`** = `str`
- **`sha256`** = `str`

## class `SyncCaptureManifestRequest(BaseModel)`

- **`conversation_id`** = `str`
- **`files`** = `List[SyncCaptureManifestFile]`

## class `SyncCaptureManifestResponse(BaseModel)`

- **`manifest`** = `str`

## class `SyncCaptureEndRequest(BaseModel)`

The phone's statement that a recording ended. Times are device-clock epoch seconds.

- **`recording_session_id`** = `str`
- **`end_type`** = `Literal['user_initiated', 'silence_backstop', 'disconnect']`
- **`last_speech_at`** = `Optional[float]`
- **`end_decided_at`** = `float`
- **`sent_at`** = `float`
- **`pending_wals`** = `int`

## class `SyncCaptureEndResponse(BaseModel)`

- **`accepted`** = `bool`
- **`retry`** = `bool`

## class `SyncUploadHoldReleaseResponse(BaseModel)`

- **`accepted`** = `bool`
