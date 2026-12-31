# `utils.messaging.adapters.media`

<small>`utils/messaging/adapters/media.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/adapters/media.py)</small>

Owned media bridge to the existing chat file and pre-recorded STT services.

**`MAX_MEDIA_BYTES`** = `20000000`

**`MAX_MEDIA_SECONDS`** = `600`

**`VOICE_REPLY`** = `"I couldn't make out that voice note — could you try again or type it?"`

**`SIZE_REPLY`** = `'Please send a smaller attachment (up to 20 MB).'`

**`DURATION_REPLY`** = `'Please send a shorter audio or video (up to 10 minutes).'`

**`FILE_REPLY`** = `'I can read PDFs, images, text files and Office documents. Please send one of those instead.'`

**`MEDIA_TYPES`** = `('image/jpeg', 'image/png', 'image/heic', 'image/heif', 'application/pdf', 'text/plain', 'text/csv', 'text/vcard', 'audi`

**`OUTBOUND_MEDIA_TYPES`** = `('image/jpeg', 'image/png', 'application/pdf', 'text/plain', 'text/csv', 'audio/ogg', 'audio/mp4', 'text/vcard')`

**`_AUDIO_EXTENSIONS`** = `{'.ogg', '.opus', '.m4a', '.aac', '.caf', '.amr', '.mp3', '.wav', '.webm', '.aiff'}`

**`_VIDEO_EXTENSIONS`** = `{'.mp4', '.mov', '.mkv', '.avi'}`


## class `MediaPreparationError(ValueError)`

Bounded reason and fixed user reply; never includes provider/user content.

### `__init__(self, reason: str, reply: str)`

## class `ChatMediaStore`

### `ingest(self, uid, attachment, data)`

### `video_digest(self, data: bytes, duration_hint: float = 0)`

### `ingest_video(self, uid, attachment, digest, transcript)`

Store a clip as its contact sheet and filmstrip; the video bytes are not kept.

### `transcribe(self, data: bytes, uid: str) -> str`

### `transcribe_pcm(self, pcm: bytes, uid: str) -> str`

### `resolve(self, uid, artifact)`

### `artifact(self, uid, file_id)`

## Functions

### `is_audio_video(attachment: InboundAttachment) -> bool`

### `is_video(attachment: InboundAttachment) -> bool`

### `decode_audio(data: bytes) -> bytes`

Decode an untrusted container to bounded 16 kHz mono signed little-endian PCM.

File-only protocols prevent containers/playlists from fetching remote resources.
FFmpeg truncates at cap+1 before buffering output, including unknown durations.

### `decode_audio_file(source: Path) -> bytes`

decode_audio for a file already on disk (an in-app upload larger than a channel's cap).

The duration cap, not the container size, bounds the PCM it returns.

### `normalize_image(attachment: InboundAttachment, data: bytes) -> tuple[InboundAttachment, bytes]`

### `contact_text(data: bytes) -> str`

Stream bounded vCard fields, skipping embedded photos without decoding them.

### `async prepare_video(media, attachment, data: bytes, uid: str)`

Frames and speech in parallel; either alone is enough to answer.

Returns (artifact or None, model note). A clip with no picture (an audio-only .mp4)
falls back to its transcript; a silent clip keeps its frames. Only when both fail
does the user get the voice-note reply.

### `async prepare_media(adapter, message, uid, session, guard)`
