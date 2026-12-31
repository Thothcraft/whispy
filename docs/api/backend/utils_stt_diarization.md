# `utils.stt.diarization`

<small>`utils/stt/diarization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/diarization.py)</small>

Config-selected diarizer adapters; no backend-specific assignment policy.

## class `DiarizerBackend(Protocol)`

### `diarize(self, pcm: bytes | bytearray | memoryview, *, deadline: float, segments, vectors, resolution) -> DiarizationResult`

## class `HttpDiarizer`

### `__init__(self, backend: str, *, reserve_attempt = None)`

### `diarize(self, pcm, *, deadline, segments = None, vectors = None, resolution = None)`

## class `LegacyAHC`

### `diarize(self, pcm, *, deadline, segments, vectors, resolution)`

## Functions

### `get_diarizer_backend() -> DiarizerBackend`

### `diarize(pcm, backend: DiarizerBackend, **kwargs) -> dict`

Whole-unit diarization on the original audio; turns/overlaps already use original clocks.

## Internal functions

### `_pcm_chunks(pcm, deadline)`
