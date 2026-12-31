# `routers.stt`

<small>`routers/stt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/stt.py)</small>

STT proxy route — authed proxy in front of the parakeet transcription service.

Step 1 of the parakeet cleanup plan (issue #8854): clients must not call the
parakeet service directly (it has no auth of its own — only the internal LB
shields it). This route puts the standard Omi auth guard plus per-UID rate
limiting in front of parakeet's `/v2/transcribe`, so the mobile app's
"Omi Parakeet" provider can migrate off the direct `parakeet.omiapi.com` URL.

The response mirrors parakeet `/v2/transcribe` verbatim:
    {"text": str, "segments": [{"start", "end", "text", "speaker"}], "detected_language": str}

**`_MAX_UPLOAD_BYTES`** = `200000000`

**`_UPSTREAM_WAIT_SECS`** = `30.0`

**`_PROBE_TIMEOUT_SECS`** = `20.0`

**`_SAFE_FILENAME_RE`** = `re.compile('[^A-Za-z0-9._-]')`

**`_MAX_FILENAME_LEN`** = `64`

**`_MAX_EXTENSION_LEN`** = `8`


## Functions

### `async stt_transcribe(request: Request, file: UploadFile = File(...), diarize: bool = Form(True), uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'stt:transcribe')))`

`@router.post('/v1/stt/transcribe', tags=['stt'])` `@allowance_operation('one_shot', live=False)`

Transcribe an uploaded audio file via parakeet. Per-user rate limited.

## Internal functions

### `async _probe_audio_seconds(audio_file: BinaryIO) -> int`

### `async _reap_probe(spawn: asyncio.Task[asyncio.subprocess.Process]) -> None`

### `async _admit(uid: str, source: str | None, seconds: int) -> None`

### `_safe_upstream_filename(filename) -> str`

Parakeet builds its temp file path from the client-supplied filename —
never forward path separators, dot-prefixed names, or overlong names.
Truncation keeps a short extension so upstream decoders that sniff by
suffix still see it.
