# `utils.stt.pre_recorded`

<small>`utils/stt/pre_recorded.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/pre_recorded.py)</small>

**`_DG_TIMEOUT`** = `httpx.Timeout(connect=10.0, read=120.0, write=30.0, pool=10.0)`

**`_MAX_PRE_RECORDED_SEGMENT_DURATION_SECONDS`** = `30.0`

**`MODULATE_FAIL_FAST_RETRY_SLEEP_MIN_SECONDS`** = `0.25`

**`MODULATE_FAIL_FAST_RETRY_SLEEP_MAX_SECONDS`** = `0.75`

**`_PARAKEET_TIMEOUT`** = `httpx.Timeout(connect=10.0, read=120.0, write=30.0, pool=10.0)`

**`_PARAKEET_URL_DOWNLOAD_TIMEOUT`** = `httpx.Timeout(connect=10.0, read=60.0, write=10.0, pool=10.0)`

**`_PARAKEET_MAX_DOWNLOAD_BYTES`** = `100 * 1024 * 1024`

**`_PARAKEET_CONTAINER_MIME_FORMATS`** = `{'audio/webm': 'webm', 'video/webm': 'webm', 'audio/mp4': 'mp4', 'video/mp4': 'mp4'}`


## class `PrerecordedSTTProvider(ABC)`

### `transcribe_url(self, audio_url: str, speakers_count: Optional[int] = None, attempts: int = 0, return_language: bool = False, diarize: bool = True, language: Optional[str] = None, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

`@abstractmethod`

### `transcribe_bytes(self, audio_bytes: bytes, sample_rate: int = 16000, diarize: bool = True, attempts: int = 0, encoding: Optional[str] = None, channels: int = 1, language: Optional[str] = None, return_language: bool = False, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

`@abstractmethod`

## class `DeepgramPrerecordedProvider(PrerecordedSTTProvider)`

### `__init__(self, model: str = 'nova-3')`

### `transcribe_url(self, audio_url: str, speakers_count: Optional[int] = None, attempts: int = 0, return_language: bool = False, diarize: bool = True, language: Optional[str] = None, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

### `transcribe_bytes(self, audio_bytes: bytes, sample_rate: int = 16000, diarize: bool = True, attempts: int = 0, encoding: Optional[str] = None, channels: int = 1, language: Optional[str] = None, return_language: bool = False, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

## class `ModulatePrerecordedProvider(PrerecordedSTTProvider)`

### `__init__(self)`

### `transcribe_url(self, audio_url: str, speakers_count: Optional[int] = None, attempts: int = 0, return_language: bool = False, diarize: bool = True, language: Optional[str] = None, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

### `transcribe_bytes(self, audio_bytes: bytes, sample_rate: int = 16000, diarize: bool = True, attempts: int = 0, encoding: Optional[str] = None, channels: int = 1, language: Optional[str] = None, return_language: bool = False, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

**Internal methods**

### `_note_served(self, provider: str) -> None`

### `_normalize_lang(self, language: Optional[str]) -> str`

## class `ParakeetAudioDecodeError(ValueError)`

A downloaded browser container cannot be made safe for Parakeet.

## class `ParakeetPrerecordedProvider(PrerecordedSTTProvider)`

### `transcribe_url(self, audio_url: str, speakers_count: Optional[int] = None, attempts: int = 0, return_language: bool = False, diarize: bool = True, language: Optional[str] = None, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

### `transcribe_bytes(self, audio_bytes: bytes, sample_rate: int = 16000, diarize: bool = True, attempts: int = 0, encoding: Optional[str] = None, channels: int = 1, language: Optional[str] = None, return_language: bool = False, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

## Functions

### `held_single_attempt()`

`@contextmanager`

The durable held-piece coordinator alone owns paid dispatch retries.

### `verification_stt_deadline(deadline: float)`

`@contextmanager`

Limit the prompt verifier's one provider attempt to its caller's budget.

### `get_prerecorded_service(language: Optional[str] = 'en') -> Tuple[str, Optional[str], str]`

Route pre-recorded STT based on STT_PRERECORDED_MODEL env var.

Iterates comma-separated models (same pattern as STT_SERVICE_MODELS for streaming).
First model allowed by the central serving policy that supports the language
wins. Disabled-provider tokens are ignored, then policy-owned defaults provide
the serving fallback. A language no capability map claims falls through to Velma
rather than failing selection.

### `get_deepgram_model_for_language(language: str) -> Tuple[str, str]`

Determine the appropriate Deepgram model and language for pre-recorded transcription.

Args:
    language: The requested language code or 'multi' for auto-detection

Returns:
    Tuple of (language_to_use, model_name)

### `deepgram_prerecorded(audio_url: str, speakers_count: Optional[int] = None, attempts: int = 0, return_language: bool = False, diarize: bool = True, language: Optional[str] = None, model: str = 'nova-3', keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

`@timeit`

Transcribe audio using Deepgram's pre-recorded API.
Returns words in same format as prerecorded for compatibility with existing postprocessing.

Args:
    audio_url: URL to the audio file
    speakers_count: Hint for number of speakers (not used by Deepgram, kept for API compatibility)
    attempts: Current retry attempt number
    return_language: If True, returns (words, language) tuple
    language: Language code to force, or 'multi' for multilingual auto-detection
    diarize: If True, enable speaker diarization
    keywords: Custom vocabulary words to boost transcription accuracy

Returns:
    List of word dicts with format: {'timestamp': [start, end], 'speaker': 'SPEAKER_XX', 'text': 'word'}
    Or tuple of (words, language) if return_language=True

### `deepgram_prerecorded_from_bytes(audio_bytes: bytes, sample_rate: int = 16000, diarize: bool = True, attempts: int = 0, encoding: Optional[str] = None, channels: int = 1, language: Optional[str] = None, model: str = 'nova-3', return_language: bool = False, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

`@timeit`

Transcribe audio bytes using Deepgram's pre-recorded API.
Returns words with speaker labels when diarize=True.

Supports both WAV format (default) and raw PCM audio.
For raw PCM, pass encoding='linear16' with appropriate sample_rate and channels.

Args:
    audio_bytes: Audio bytes (WAV format or raw PCM)
    sample_rate: Audio sample rate in Hz (required for raw PCM, ignored for WAV)
    diarize: If True, enable speaker diarization
    attempts: Current retry attempt number
    encoding: Audio encoding format (e.g. 'linear16' for raw PCM). None for WAV.
    channels: Number of audio channels (default 1 for mono)
    language: Language code for transcription, or None for auto-detect
    model: Deepgram model name (default 'nova-3')
    return_language: If True, returns (words, language) tuple
    keywords: Custom vocabulary words to boost transcription accuracy

Returns:
    List of word dicts with format: {'timestamp': [start, end], 'speaker': 'SPEAKER_XX', 'text': 'word'}
    Or tuple of (words, language) if return_language=True

### `modulate_batch_words(result: Any, return_language: bool, language: Optional[str]) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

Parse one Velma batch 2xx body; shared by the sync and async clients. Raises on bad shapes.

### `modulate_prerecorded_from_bytes(audio_bytes: bytes, sample_rate: int = 16000, diarize: bool = True, attempts: int = 0, return_language: bool = False, language: Optional[str] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

`@timeit`

### `modulate_prerecorded_from_bytes_with_soniox(audio_bytes: bytes, sample_rate: int = 16000, diarize: bool = True, attempts: int = 0, return_language: bool = False, language: Optional[str] = None, provider_served: Optional[Callable[[str], None]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

`@_modulate_failover_scope()`

Run Modulate, then one bounded Soniox submission only for credit/quota refusal.

### `modulate_prerecorded(audio_url: str, speakers_count: Optional[int] = None, attempts: int = 0, return_language: bool = False, diarize: bool = True, language: Optional[str] = None, *, provider_served: Optional[Callable[[str], None]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

`@timeit` `@_modulate_failover_scope()`

### `parakeet_prerecorded_from_bytes(audio_bytes: bytes, sample_rate: int = 16000, diarize: bool = True, attempts: int = 0, encoding: Optional[str] = None, channels: int = 1, language: Optional[str] = None, return_language: bool = False) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

`@timeit`

### `parakeet_prerecorded(audio_url: str, speakers_count: Optional[int] = None, attempts: int = 0, return_language: bool = False, diarize: bool = True, language: Optional[str] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

`@timeit`

### `get_prerecorded_provider(language: Optional[str] = 'en', *, selected_service: Optional[Tuple[str, Optional[str], str]] = None) -> PrerecordedSTTProvider`

Construct exactly the language-aware provider selected for telemetry.

### `prerecorded(audio_url: str, speakers_count: Optional[int] = None, attempts: int = 0, return_language: bool = False, diarize: bool = True, language: Optional[str] = None, model: str = 'nova-3', keywords: Optional[Sequence[str]] = None, *, selected_service: Optional[Tuple[str, Optional[str], str]] = None, return_provider: bool = False, on_provider_served: Optional[Callable[[str, str], None]] = None) -> Any`

Route pre-recorded URL transcription through STT_PRERECORDED_MODEL.

### `prerecorded_from_bytes(audio_bytes: bytes, sample_rate: int = 16000, diarize: bool = True, attempts: int = 0, encoding: Optional[str] = None, channels: int = 1, language: Optional[str] = None, model: str = 'nova-3', return_language: bool = False, keywords: Optional[Sequence[str]] = None, *, return_provider: bool = False) -> Any`

Route pre-recorded bytes transcription through STT_PRERECORDED_MODEL.

### `postprocess_words(words: List[Dict[str, Any]], duration: int, skip_n_seconds: int = 0, *, preserve_timestamps: bool = False) -> List[TranscriptSegment]`

## Internal functions

### `_modulate_failover_scope()`

`@contextmanager`

### `_verification_timeout(default: httpx.Timeout | float) -> httpx.Timeout | float`

### `_fail_fast_retry_sleep() -> None`

### `_deepgram_client_for_request() -> DeepgramClient`

Fail closed: Deepgram retired 2026-08-27 (no contract); do not route or add keys.

### `_modulate_soniox_failover_reason(error: BaseException) -> Optional[str]`

Only account-state refusals and breaker openings may spend a second vendor attempt.

### `_normalize_parakeet_download(audio_bytes: bytes, content_type: str | None) -> bytes`

Convert browser containers to WAV before Parakeet's WAV-only batch path.

### `_parakeet_assign_speaker_sync(wav_bytes: bytes, sample_rate: int, seg_start: float, seg_end: float, centroids: List[np.ndarray[Any, Any]], counts: List[int]) -> str`

### `_extract_pcm_segment_from_wav(wav_bytes: bytes, start: float, end: float) -> bytes`

### `_wrap_pcm_as_wav(pcm_bytes: bytes, sample_rate: int, channels: int, bits_per_sample: int = 16) -> bytes`

### `_words_cleaning(words: List[Dict[str, Any]], *, preserve_timestamps: bool = False) -> List[Dict[str, Any]]`

### `_retrieve_user_speaker_id(words: List[Dict[str, Any]], skip_n_seconds: int) -> Optional[str]`

### `_merge_segments(words: List[Dict[str, Any]], skip_n_seconds: int, user_speaker_id: Optional[str]) -> List[Dict[str, Any]]`

### `_capitalize_first(text: str) -> str`

Capitalize only the first character; providers already return cased names, acronyms and "I".

### `_segments_as_objects(segments: List[Dict[str, Any]], *, preserve_timestamps: bool = False) -> List[TranscriptSegment]`
