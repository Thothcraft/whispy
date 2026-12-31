# `utils.other.audio_opus`

<small>`utils/other/audio_opus.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/audio_opus.py)</small>

**`OPUS_SAMPLE_RATE`** = `16000`

**`OPUS_CHANNELS`** = `1`

**`OPUS_FRAME_DURATION_MS`** = `20`

**`OPUS_FRAME_SIZE`** = `OPUS_SAMPLE_RATE * OPUS_FRAME_DURATION_MS // 1000`


## Functions

### `opus_packet_samples(packet: bytes, sample_rate: int) -> int`

Count samples from RFC 6716 TOC/framing bytes; no native decoder needed.

This proves duration geometry only, not successful decoding of the payload.

### `encode_pcm_to_opus(pcm_data: bytes, sample_rate: int = OPUS_SAMPLE_RATE, channels: int = OPUS_CHANNELS) -> bytes`

Encode PCM16 audio to Opus.

Format: 4-byte little-endian packet count, then for each packet:
2-byte little-endian length prefix followed by the Opus packet bytes.
This allows exact reconstruction on decode.

Args:
    pcm_data: Raw PCM16 audio bytes
    sample_rate: Sample rate in Hz (default 16000)
    channels: Number of audio channels (default 1)

Returns:
    Length-prefixed Opus packets as bytes

### `decode_opus_to_pcm(opus_data: bytes, sample_rate: int = OPUS_SAMPLE_RATE, channels: int = OPUS_CHANNELS) -> bytes`

Decode length-prefixed Opus packets back to PCM16.

Args:
    opus_data: Length-prefixed Opus packets (from encode_pcm_to_opus)
    sample_rate: Sample rate in Hz (default 16000)
    channels: Number of audio channels (default 1)

Returns:
    Raw PCM16 audio bytes

Raises:
    ValueError: If opus_data is too short or has invalid header/packet structure

## Internal functions

### `_get_opuslib() -> Any`
