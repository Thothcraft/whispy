# `utils.stt.speech_clock`

<small>`utils/stt/speech_clock.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/speech_clock.py)</small>

Last-speech clock for batch-only listen sockets.

Batch-only sockets run no live STT, so the lifecycle loop only had the audio
clock, and a pendant that keeps streaming through silence never reached its
quiet timeout: separate conversations merged until the device disconnected.
This runs the local Silero model the VAD gate and sync segmentation already use
and records the wall time of the latest sustained speech. A model failure marks
the clock failed, and the caller falls back to the audio clock.

**`SPEECH_THRESHOLD`** = `0.5`

**`MIN_SPEECH_WINDOWS`** = `3`


## class `SpeechClock`

### `__init__(self, sample_rate: int, *, opened_at: float) -> None`

### `accept(self, pcm16: bytes, at: float) -> None`

Score decoded mono PCM16 received at wall time `at`. Never raises.

## Functions

### `quiet_since(clock: Optional[SpeechClock], row_created_at: Optional[datetime], now: float) -> Optional[float]`

Wall time a batch-owned row's quiet timeout counts from.

None means no trustworthy speech clock (use the audio clock). A row created
by this socket that has heard no speech returns `now`: an
all-silent row stays open rather than closing into an empty recording every
timeout. A row resumed from an earlier socket may hold speech this clock
never heard, so its resume counts as speech: the row stays open for one
full timeout after each reconnect.

### `rotation_due(clock: Optional[SpeechClock], row_created_at: Optional[datetime], now: float, *, min_age: float, pause: float, max_age: float) -> bool`

Whether a v3 recording should seal now so its transcript keeps flowing during a long capture.

It seals at the first short pause once `min_age` old, or at `max_age` without one. A row
with no speech heard by this clock never rotates. Without a trustworthy clock only the cap
applies.
