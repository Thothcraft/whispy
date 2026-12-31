# `utils.other.audio_raw_read_metrics`

<small>`utils/other/audio_raw_read_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/audio_raw_read_metrics.py)</small>

Closed raw-read outcomes; never include capture identity or exception text.

**`RESULTS`** = `frozenset({'ok', 'coverage_mismatch', 'checksum_mismatch', 'decode_error', 'decrypt_error', 'identity_mismatch', 'no_pac`

**`CODECS`** = `frozenset({'opus', 'flac', 'pcm16', 'pcm8'})`

**`RAW_READ`** = `Counter('omi_audio_raw_read_total', 'Raw audio read outcomes', ['result'])`

**`EXCLUSIONS`** = `Counter('omi_audio_raw_pack_exclusions_total', 'Raw inventory exclusions', ['reason'])`


## class `CoverageMismatch(ValueError)`

## class `ChecksumMismatch(ValueError)`

## class `DecodeError(ValueError)`

## class `DecryptError(ValueError)`

## Functions

### `exclude(reason: str) -> None`

### `error_result(error: Exception) -> str`

### `record(result: str, codec: str | None = None) -> None`

### `log_failure(result: str, codec: str | None = None) -> None`
