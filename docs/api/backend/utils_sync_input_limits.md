# `utils.sync.input_limits`

<small>`utils/sync/input_limits.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/input_limits.py)</small>

Backfill admission and worker bounds, including compressed expansion.

Reject before admission rather than acknowledging only a prefix of a recording.
Workers apply the same contract to older staging; oversized legacy jobs remain
retryable with their cloud audio intact for an operator to restore capacity.

**`MAX_BACKFILL_FILES`** = `20`

**`MAX_BACKFILL_RAW_BYTES`** = `64 * 1024 ** 2`

**`MAX_BACKFILL_AUDIO_BYTES`** = `64 * 1024 ** 2`

**`MAX_BACKFILL_SECONDS`** = `3600`

**`MAX_BACKFILL_FRAMES`** = `360000`

**`MAX_FRAME_BYTES`** = `65536`

**`OPUS_FRAME_SAMPLES`** = `frozenset((40, 80, 160, 320, 640, 960, 1280, 1920))`

**`PROBE_MAX_FILES`** = `8`

**`PROBE_MAX_RAW_BYTES`** = `2 * 1024 ** 2`

**`PROBE_MAX_AUDIO_BYTES`** = `4 * 1024 ** 2`

**`PROBE_MAX_SECONDS`** = `60`

**`PROBE_MAX_FRAMES`** = `4096`


## class `BackfillInputLimitExceeded(ValueError)`

Not suitable for a 4-GiB worker; no raw payload in the error.

## class `BackfillStoragePressure(RuntimeError)`

Tmpfs saturation is retryable capacity pressure, never invalid audio.

## Functions

### `raise_sync_storage_pressure(error: Exception) -> None`

### `sync_pcm_format(filename: str) -> tuple[int, int] | None`

Shared with the decoder, including legacy missing-rate fallback names.

### `validate_language_probe_paths(paths: list[str]) -> None`

Refuse a large upload before duplicate decode; never qualify a truncated prefix.

The same codec-aware expansion proof as backfill, with a smaller closed
resource profile. Accepted files still use the unchanged canonical decoder.

### `validate_backfill_uploads(files: list[UploadFile]) -> None`

413 before local staging, content claims, 202, or client custody release.

### `validate_backfill_paths(paths: list[str]) -> None`

Recheck staged input on every attempt; bounded reads, no PCM allocation.

## Internal functions

### `_validate(streams: Iterable[tuple[str, BinaryIO]], *, probe_only: bool = False) -> None`
