# `utils.audio_cleanup_custody`

<small>`utils/audio_cleanup_custody.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/audio_cleanup_custody.py)</small>

Capture-window preservation for routine cleanup only, never privacy erasure.

**`DEFAULT_HOLD_WINDOWS`** = `'2026-10-22T13:36:30Z..2026-10-24T07:16:00Z'`


## Functions

### `cleanup_hold_reason(capture_at, duration_seconds = None) -> str | None`

Closed intervals; missing provenance/config holds rather than authorizes.

An unknown end can overlap any later window. This deliberately retains
older legacy artifacts lacking duration until their range is established.
Only the explicit kill switch disables preservation, not empty config.

## Internal functions

### `_epoch(value)`
