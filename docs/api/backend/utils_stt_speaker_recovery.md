# `utils.stt.speaker_recovery`

<small>`utils/stt/speaker_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/speaker_recovery.py)</small>

Bounded fresh-PCM recovery of an exhausted live voice allowance.

**`RECOVERY_ATTEMPTS_PER_TRANCHE`** = `3`

**`RECOVERY_MAX_TRANCHES`** = `2`

**`RECOVERY_FRESH_SECONDS`** = `10`

**`RECOVERY_COOLDOWN_SECONDS`** = `30`

**`MAX_RECOVERED_VOICE_ATTEMPTS`** = `18`


## class `VoiceRecovery`

Decorators: `dataclass`

- **`ring_ref`** = `Optional[ReferenceType[AudioRingBuffer]]`
- **`watermark`** = `int`
- **`audio_watermark`** = `float`
- **`next_grant_at`** = `float`
- **`checkpoint_audio_watermark`** = `float`
- **`query_audio_watermark`** = `float`
- **`fresh_bytes`** = `int`
- **`tranches`** = `int`
- **`has_evidence`** = `bool`
- **`accepted`** = `bool`

### `checkpoint(cls, ring: Optional[AudioRingBuffer], now: float) -> 'VoiceRecovery'`

`@classmethod`

### `observe(self, ring: object, ranges: list[tuple[float, float]]) -> None`

### `selection_watermark(self, attempts: int, base: int) -> float`

### `grant(self, now: float, *, attempts: int = 0, base: int = 12) -> bool`

### `attempt_limit(self, base: int) -> int`

## Functions

### `recovery_voice_blocked(matcher: Any, voice: int, now: float, socket_blocked: bool, recovery_audio: bool, *, base: int = 12) -> bool`

Keep the original allowance; recheck eligibility before every extra query.
