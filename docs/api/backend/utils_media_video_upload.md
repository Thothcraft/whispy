# `utils.media.video_upload`

<small>`utils/media/video_upload.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/media/video_upload.py)</small>

Chat video attachments: a clip, or frames a client sampled, become one FileChat row.

Shared by the in-app upload routes and the messaging channels. The stored chat file is the
overview contact sheet (an ordinary image to every reader); ``FileChat.video`` carries the
frame times, the filmstrip for closer looks, and the encrypted transcript.

**`_STT_POOL`** = `ThreadPoolExecutor(max_workers=4, thread_name_prefix='chat-video-stt')`

**`VIDEO_UNREADABLE`** = `"Couldn't read that video. Try a different clip, or send a screenshot."`


## Functions

### `store_video(uid: str, name: str, digest: VideoDigest, transcript: str) -> Dict[str, Any]`

Upload the sheet and filmstrip, save the FileChat row, and return it (with ``size``).

### `video_from_file(uid: str, path: Path, name: str) -> Dict[str, Any]`

An uploaded clip: frames and speech in parallel, then the stored row.

Raises VideoFramesError when the clip has no decodable picture.

### `video_from_frames(uid: str, name: str, frames: Sequence[bytes], times: Sequence[float], duration: float, audio_path: Optional[Path] = None) -> Dict[str, Any]`

Frames (and optionally the audio track) a client sampled on device.

## Internal functions

### `_transcribe_file(path: Path, uid: str) -> str`

Speech in the clip, or '' when there is none (a muted video note) or STT fails.
