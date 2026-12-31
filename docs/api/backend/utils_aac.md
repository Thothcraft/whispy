# `utils.aac`

<small>`utils/aac.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/aac.py)</small>

## class `AACDecodeError(Exception)`

A frame the AAC decoder rejected.

The listen receiver's decode-failure contract (``_record_decode_failure``:
per-frame warning with the codec's own message, streak counter, and the
one-shot ``silent_mic`` fallback at ``DECODE_FAILURE_STREAK_ALERT``) hangs
off the decoder *raising*. ``opuslib`` raises ``OpusError``; before this
class existed, ``AACDecoder.decode`` caught ``av.AVError`` and returned
``b''``, so a fully undecodable AAC stream recorded a whole session with
no transcript, no ring buffer, no fallback metric — and the only trace was
FFmpeg's context-free ``ERROR:libav.aac:Channel element … is not
allocated`` native line per frame (~130/30min in prod, Loop S sensor).
The message is the FFmpeg error verbatim (``Invalid data found when
processing input data``, ``Input buffer exhausted…``), the same
codec-owns-the-detail convention the opus path uses.

## class `NativeDuplicateSuppressionFilter(logging.Filter)`

Drops FFmpeg's re-report of a frame our decode already rejected.

### `filter(self, record: logging.LogRecord) -> bool`

## class `AACDecoder`

### `__init__(self, uid: str = '', session_id: str = '', sample_rate: int = 16000, channels: int = 1)`

### `decode(self, aac_data: bytes) -> bytes`

Decode one AAC frame with ADTS header into resampled PCM bytes.

Raises AACDecodeError when FFmpeg rejects the frame (corrupt, truncated,
or mid-stream desync — the shapes behind the prod ``libav.aac`` error
signatures). Callers that keep the socket alive on a dropped frame must
report the failure (the listen receiver does, via its decode-failure
streak); swallowing it here is what made corrupt AAC streams silent.

Returns b'' for benign no-output input: an empty payload, or a packet
the decoder accepted without emitting frames yet (encoder priming).
