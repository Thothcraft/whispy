# `routers.chat_video`

<small>`routers/chat_video.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/chat_video.py)</small>

Chat video attachments: device-sampled frames, and the clip branch of /v2/files.

A video is read as stills plus speech (utils/media/video_frames.py); the clip is never stored.

**`_VIDEO_SUFFIXES`** = `{'.mp4', '.mov', '.m4v', '.webm', '.mkv', '.avi', '.3gp'}`

**`MB`** = `1024 * 1024`

**`MAX_VIDEO_FRAME_BYTES`** = `MB // 2`

**`MAX_VIDEO_AUDIO_BYTES`** = `20 * MB`

**`VIDEO_FRAMES_LIMITS`** = `MultipartLimits(max_files=video_upload.MAX_CANDIDATES + 1, max_fields=3, max_body_size=32 * MB)`


## Functions

### `is_video_upload(name: str, content_type: Optional[str]) -> bool`

### `store_uploaded_clip(uid: str, path: Path, name: str) -> FileChat`

A whole clip sent to /v2/files: sampled here, stored as its sheet + filmstrip.

### `upload_video_frames_chat(frames: List[UploadFile] = File(..., description='JPEG or PNG stills sampled from the clip, in time order (at most 48).'), frame_times: str = Form(..., max_length=4096, description="JSON array of each frame's time in seconds."), duration_seconds: float = Form(..., ge=0, le=36000), name: str = Form('video.mov', max_length=255), audio: Optional[UploadFile] = File(None, description="The clip's audio track (m4a/aac/ogg), for its transcript."), uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'file:upload')))`

`@router.post('/v2/files/video', response_model=List[FileChat], tags=['chat'])` `@max_part_size(MAX_VIDEO_AUDIO_BYTES)` `@multipart_limits(VIDEO_FRAMES_LIMITS)`

A video the client sampled on device: stills (and audio) instead of the whole clip.

Same result as uploading the clip to /v2/files: one chat file whose image is a numbered
contact sheet of the clip's most distinct frames.

## Internal functions

### `_frame_times(raw: str, count: int) -> List[float]`

One finite, non-negative number of seconds per frame, or a 400.
