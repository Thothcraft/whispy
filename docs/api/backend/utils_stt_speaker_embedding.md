# `utils.stt.speaker_embedding`

<small>`utils/stt/speaker_embedding.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/speaker_embedding.py)</small>

**`MIN_EMBEDDING_AUDIO_DURATION`** = `float(os.getenv('MIN_EMBEDDING_AUDIO_DURATION', '0.5'))`


## Functions

### `speaker_embedding_configured() -> bool`

Return whether this process can call the hosted speaker-embedding API.

### `extract_embedding(audio_path: str) -> np.ndarray[Any, Any]`

Extract speaker embedding from an audio file using hosted API.

Args:
    audio_path: Path to audio file (wav format recommended)

Returns:
    numpy array of shape (1, D) where D is embedding dimension

### `extract_embedding_from_bytes(audio_data: bytes, filename: str = 'audio.wav', *, client: httpx.Client | None = None, timeout: float = 300.0, use_cache: bool = True) -> np.ndarray[Any, Any]`

Extract speaker embedding from audio bytes using hosted API.

Args:
    audio_data: Raw audio bytes (wav format)
    filename: Filename to use in the request
    client: Reused connection pool for callers embedding many clips in a row
    timeout: Per-request timeout in seconds

Returns:
    numpy array of shape (1, D) where D is embedding dimension

Raises:
    ValueError: If audio is too short for speaker embedding

### `async async_extract_embedding(audio_path: str) -> np.ndarray[Any, Any]`

Async version of extract_embedding using httpx.AsyncClient.

### `async async_extract_embedding_from_bytes(audio_data: bytes, filename: str = 'audio.wav') -> np.ndarray[Any, Any]`

Async version of extract_embedding_from_bytes using httpx.AsyncClient.

### `compare_embeddings(embedding1: np.ndarray[Any, Any], embedding2: np.ndarray[Any, Any]) -> float`

Compare two speaker embeddings using cosine distance.

Args:
    embedding1: First embedding array (1, D)
    embedding2: Second embedding array (1, D)

Returns:
    Cosine distance (0.0 = identical, 2.0 = opposite)
    Lower values indicate more similar speakers.
    Returns 2.0 (max distance) if embeddings have different dimensions.

## Internal functions

### `_get_wav_duration(audio_data: bytes) -> float`

Get duration in seconds from WAV bytes. Returns 0.0 on parse failure.

### `_speaker_embedding_url() -> str`

### `_warn_unconfigured() -> None`

Emit one process-wide warning when speaker embedding is off due to config.

### `_get_api_url() -> str`

Get the speaker embedding API URL from environment.

### `_cached(audio_data: bytes, api_url: str)`

### `_read_file(path: str) -> bytes`
