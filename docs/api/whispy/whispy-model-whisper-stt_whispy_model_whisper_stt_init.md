# `whispy-model-whisper-stt.whispy_model_whisper_stt`

<small>`whispy-model-whisper-stt/whispy_model_whisper_stt/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-model-whisper-stt/whispy_model_whisper_stt/__init__.py)</small>

whisper-stt — installable speech-to-text model for Whispy.

Consumes microphone windows (``pcm_s16le`` payloads, any source device —
local mic, LAN Pi mic, recorded fixture) and emits a ``speech_to_text``
prediction whose ``attributes["text"]`` carries the transcript.

Backends (first configured/available wins):

- ``faster-whisper`` (CTranslate2 — CPU INT8, no torch needed)
- ``openai-whisper`` (torch)

Config::

    {
        "variant": "base.en",      # model size
        "device": "cpu",
        "compute_type": "int8",
        "backend": "faster",       # faster | openai
        "input": "audio",          # bound input name
        "language": "en",
    }

The Pi that captured the audio needs none of these dependencies — only
the execution node installs this package.

## class `WhisperSttModel(Processor)`

Speech-to-text over PCM audio windows via Whisper.

### `__init__(self, config: Optional[Dict[str, Any]] = None)`

### `metadata(self) -> ProcessorMeta`

### `health(self) -> Dict[str, Any]`

### `predict(self, window: SensorWindow) -> Prediction`

**Internal methods**

### `_free_memory_mb() -> Optional[float]`

`@staticmethod`

Available physical RAM in MiB (None when unknown).

### `_load(self) -> bool`

### `_pcm_bytes(self, samples) -> bytes`

### `_audio_float(self, pcm: bytes)`
