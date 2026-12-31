# `utils.other.audio_singleflight`

<small>`utils/other/audio_singleflight.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/audio_singleflight.py)</small>

Coalesce concurrent synchronous rebuilds; failures release admission for retry.

**`_MAX_FLIGHTS`** = `2000`


## Functions

### `coalesce_rebuild(function)`
