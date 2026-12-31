# `utils.speaker_sample`

<small>`utils/speaker_sample.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_sample.py)</small>

Speaker sample verification and storage utilities.

Provides functions for:
- Verifying and transcribing speech samples
- Downloading samples from GCS
- Deleting samples from GCS

**`MIN_WORDS`** = `5`

**`MIN_CONTAINMENT`** = `0.9`

**`MIN_DOMINANT_SPEAKER_RATIO`** = `0.7`

**`NON_SPACE_DELIMITED_LANGUAGES`** = `frozenset({'zh', 'ja', 'th'})`

**`MIN_CJK_CHARS`** = `12`


## Functions

### `async verify_and_transcribe_sample(audio_bytes: bytes, sample_rate: int, expected_text: Optional[str] = None, language: Optional[str] = None) -> Tuple[Optional[str], bool, str]`

Transcribe audio and verify quality using PR #4291 rules.

Checks:
1. Transcription has at least MIN_WORDS words (MIN_CJK_CHARS characters for
   non-space-delimited languages, see NON_SPACE_DELIMITED_LANGUAGES)
2. Dominant speaker accounts for >= MIN_DOMINANT_SPEAKER_RATIO of words (via diarization)
3. Transcribed text has >= MIN_CONTAINMENT containment in expected text (if provided)

Args:
    audio_bytes: WAV format audio bytes
    sample_rate: Audio sample rate in Hz
    expected_text: Expected text from the segment for comparison (optional)
    language: Language of the sample, so it's transcribed in the right language instead of
        silently defaulting to English (optional)

Returns:
    (transcript, is_valid, reason): Tuple of (str or None, bool, str)
    - reason "transcription_failed" indicates transient API error (sample should be kept)
    - other reasons indicate quality issues (sample may be dropped)

### `verify_and_transcribe_sample_in_worker(audio_bytes: bytes, sample_rate: int, expected_text: Optional[str], language: Optional[str], deadline: float) -> Tuple[Optional[str], bool, str]`

Verify list clips inside the isolated worker without borrowing a shared STT thread.

### `download_sample_audio(sample_path: str) -> bytes`

Download speech sample audio from GCS.

Args:
    sample_path: GCS path to the sample (e.g., '{uid}/people_profiles/{person_id}/{filename}.wav')

Returns:
    Audio bytes (WAV format)

Raises:
    NotFound: If the sample doesn't exist

### `delete_sample_from_storage(sample_path: str) -> bool`

Delete speech sample from GCS.

Args:
    sample_path: GCS path to the sample

Returns:
    True if deleted, False if not found

## Internal functions

### `_validate_transcription(raw_words: Any, expected_text: Optional[str], language: Optional[str]) -> Tuple[Optional[str], bool, str]`
