# `utils.other.audio_chunks`

<small>`utils/other/audio_chunks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/audio_chunks.py)</small>

Stored PCM iteration and invocation-scoped I/O shared by speaker readers.

**`MAX_SPEAKER_DOWNLOADS`** = `32`

**`MAX_SPEAKER_BYTES`** = `64 * 1024 * 1024`

**`MAX_SPEAKER_READ_SECONDS`** = `30.0`

**`MAX_SPEAKER_PCM_POOL_BYTES`** = `512 * 1024 * 1024`


## class `AudioChunkReadSession`

One lazy listing, decoded cache and storage budget per teaching invocation.

### `__init__(self, uid: str, conversation_id: str, sample_rate: int = 16000)`

### `in_budget(self)`

### `chunks(self)`

`@property`

### `fetch(self, path: str) -> Optional[bytes]`

`@object_get_reader(Reader.SPEAKER_EVIDENCE)`

### `release_pcm(self) -> None`

Return this session's decoded PCM to the pool; its cached proofs are gone after this.

### `__del__(self)`

**Internal methods**

### `_failure(self, reason: str)`

### `_reserve_pcm(self, size: int) -> bool`

## Functions

### `chunk_start(chunk) -> float`

### `chunk_end_upper_bound(chunk, sample_rate: int) -> Optional[float]`

### `iter_audio_chunk_pcm(uid: str, conversation_id: str, wanted: Callable[[float, Optional[float]], bool], sample_rate: int = 16000, *, single_chunks_only: bool = False, newest_first: bool = False, max_downloads: Optional[int] = None, session: Optional[AudioChunkReadSession] = None, window_start: Optional[float] = None, chunk_filter: Optional[Callable[[Dict[str, Any]], bool]] = None) -> Iterator[Tuple[float, bytes]]`

Yield individual decoded blobs; an optional session shares listing/cache/budget.

Other transcription/matching readers retain their existing admission policy.
