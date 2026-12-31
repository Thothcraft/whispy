# `utils.sync.files`

<small>`utils/sync/files.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/files.py)</small>

**`MAX_SYNC_FRAME_BYTES`** = `65536`


## Functions

### `decode_opus_file_to_wav(opus_file_path: str, wav_file_path: str, sample_rate: int = 16000, channels: int = 1, frame_size: int = 160, decoded_frame_samples: Optional[list[int]] = None) -> bool`

Decode an Opus file with length-prefixed frames to WAV format.

Writes directly to WAV file to avoid accumulating all PCM data in memory.

### `get_timestamp_from_path(path: str) -> int | float`

### `retrieve_file_paths(files: List[UploadFile], uid: str) -> List[str]`

### `get_wav_duration(wav_path: str) -> float`

Get WAV file duration without loading entire file into memory.

### `decode_pcm_file_to_wav(pcm_file_path: str, wav_file_path: str, sample_rate: int = 16000, channels: int = 1, sample_width: int = 2, decoded_frame_samples: Optional[list[int]] = None) -> bool`

Decode a length-prefixed PCM .bin file to WAV.

The file format is: [4-byte uint32 frame_length][frame_bytes] repeated.
Each frame contains raw PCM samples (no encoding).
sample_width: 2 for pcm16, 1 for pcm8.

### `detect_source_from_filenames(filenames: List[Optional[str]]) -> ConversationSource`

Detect the conversation source for a /v2/sync-local-files batch from uploaded filenames.

Keeps the original first-match-wins loop semantics: the first filename that carries a known
marker sets the source and stops the scan. limitless is checked before phone so a limitless
file never loses to phone. 'omibatchphone' also covers the 'omibatchphoneauto' offline
auto-switch variant; 'phonemic' covers the phone-mic WAL fallback uploads. Defaults to omi.

### `decode_files_to_wav(files_path: List[str], decoded_frames: Optional[dict[str, list[int]]] = None) -> List[str]`

`@sync_phase('decode_vad')`

Decode each uploaded sync file, isolating unreadable files from their batch.

A batch shares one sync job, so failing the whole batch on a single bad file
discards every sibling recording and leaves the client retrying the same
doomed set forever. Unreadable files are dropped individually; the request
only fails when nothing in the batch decoded.

## Internal functions

### `_get_opus_decoder_class() -> Any`

### `_opus_raw_frame_writes_enabled() -> bool`

### `_is_pcm_codec(filename: str) -> bool`

Check if the filename indicates a PCM codec (pcm8 or pcm16).
