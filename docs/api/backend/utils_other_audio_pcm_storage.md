# `utils.other.audio_pcm_storage`

<small>`utils/other/audio_pcm_storage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/audio_pcm_storage.py)</small>

Optional lossless representation for new custody PCM; never a retention policy.

**`DECISIONS`** = `Counter('omi_audio_pcm_storage_total', 'New PCM representation attempts', ['result'])`

**`INPUT_BYTES`** = `Counter('omi_audio_pcm_storage_input_bytes_total', 'PCM bytes admitted to encoding attempts, including retries')`

**`SAVED_BYTES`** = `Counter('omi_audio_pcm_storage_saved_bytes_total', 'Bytes saved by verified encoding attempts')`

**`STORAGE_SECONDS`** = `Histogram('omi_audio_pcm_storage_seconds', 'Optional PCM representation time before immutable custody commit, including `

**`STAGE_SECONDS`** = `Histogram('omi_audio_pcm_storage_stage_seconds', 'Wall time of one optional codec child that actually ran, by stage and `

**`STAGE_TIMEOUT_OVERSHOOT_SECONDS`** = `Histogram('omi_audio_pcm_storage_stage_timeout_overshoot_seconds', 'Timed-out child wall time beyond its granted timeout`

**`_ENCODERS`** = `threading.BoundedSemaphore(1)`

**`_TIMEOUT_SECONDS`** = `2`

**`_TOTAL_BUDGET_SECONDS`** = `0.4`

**`_DECODE_RESERVE_SECONDS`** = `0.08`

**`_MIN_BYTES`** = `32000`

**`_MAX_BYTES`** = `16 * 1024 * 1024`


## Functions

### `compact_pcm(pcm: bytes, sample_rate: int, channels: int) -> tuple[bytes, str]`

`@STORAGE_SECONDS.time()`

Return FLAC only when smaller and independently decoded byte-for-byte.

Existing FLAC readers need no new container/version. Missing ffmpeg, busy
workers, timeouts, codec errors and incompressible data all retain PCM.
Limits bound optional work before the existing durable commit barrier: one
codec child per process and a shared wall-clock budget for encode+decode, so
a pack that cannot finish in time keeps PCM instead of delaying custody.

## Internal functions

### `_stage_timeout(deadline: float, reserve: float = 0.0) -> float`

Per-subprocess cap shrunk to what the shared optional budget still allows.
