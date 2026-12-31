# `utils.listen_audio`

<small>`utils/listen_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/listen_audio.py)</small>

Pure multi-channel listen audio helpers.

Kept below the router layer so the websocket session and its unit tests use
one implementation instead of maintaining copies of PCM mixing logic.

## class `ChannelConfig`

Decorators: `dataclass(frozen=True)`

- **`channel_id`** = `int`
- **`label`** = `str`
- **`is_user`** = `bool`
- **`speaker_label`** = `str`

## Functions

### `build_channel_config(source: str) -> List[ChannelConfig]`

### `mix_n_channel_buffers(buffers: List[bytearray]) -> bytes`

Mix signed-16-bit mono buffers, clipping the result to int16.

### `resample_pcm(pcm_data: bytes, source_rate: int, target_rate: int) -> bytes`

Resample PCM by deterministic duplication/decimation for stream routing.
