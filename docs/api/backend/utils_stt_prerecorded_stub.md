# `utils.stt.prerecorded_stub`

<small>`utils/stt/prerecorded_stub.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/prerecorded_stub.py)</small>

Deterministic pre-recorded STT stub for offline harness sessions.

Mirrors the ``OMI_LLM_STUB`` pattern (``utils.llm.desktop_llm_stub``): an
env-gated in-process stand-in so ``PROVIDER_MODE=offline`` sessions can
complete transcript -> conversation end-to-end without any provider
credential. Without it, an uploaded capture dead-ends at
``PrerecordedSTTConfigurationError`` (the hosted parakeet URL is a provider
secret that offline stages strip by design) and the conversation stays
unfinalized forever.

The stub is double-gated — ``OMI_STT_STUB`` truthy AND an offline provider
stage — and that flag is set only in dev-harness child environments
(``scripts/dev-harness/dev_harness/config.py``). It can never activate in a
production-family process.

Transcripts are deliberately self-declaring synthetic text so harness output
can never be mistaken for real transcription quality — in the app UI or in
session evidence.

**`_STUB_TEXT`** = `('[offline', 'stub', 'transcript', '—', 'no', 'real', 'speech', 'recognized]')`

**`_WORD_SPACING_S`** = `0.6`

**`_WORD_DURATION_S`** = `0.5`


## class `PrerecordedStubProvider(PrerecordedSTTProvider)`

Deterministic single-speaker transcript; ignores the audio entirely.

### `transcribe_url(self, audio_url: str, speakers_count: Optional[int] = None, attempts: int = 0, return_language: bool = False, diarize: bool = True, language: Optional[str] = None, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

### `transcribe_bytes(self, audio_bytes: bytes, sample_rate: int = 16000, diarize: bool = True, attempts: int = 0, encoding: Optional[str] = None, channels: int = 1, language: Optional[str] = None, return_language: bool = False, keywords: Optional[Sequence[str]] = None) -> Union[List[Dict[str, Any]], Tuple[List[Dict[str, Any]], str]]`

## Functions

### `stub_flag_is_truthy(value: str) -> bool`

### `prerecorded_stub_enabled(environ: Optional[Mapping[str, str]] = None) -> bool`

## Internal functions

### `_stub_words() -> List[Dict[str, Any]]`
