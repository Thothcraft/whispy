# `utils.speaker_audio`

<small>`utils/speaker_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_audio.py)</small>

Speaker clips: proven sample placement with legacy batch compatibility.

An unverified batch keeps main's timing behavior and is never reported as proven
coverage. Teaching still applies its text-containment and dominant-speaker gates.

**`MAX_SPEAKER_CLIP_SECONDS`** = `12.0`

**`MAX_SPEAKER_CLIP_BLOBS`** = `MAX_SPEAKER_DOWNLOADS`

**`CLIP_CALLERS`** = `('teaching', 'owner_confirmation', 'preview', 'unknown')`


## Functions

### `legacy_speaker_clip_pcm(uid: str, conversation_id: str, start: float, end: float, sample_rate: int = 16000, *, session: Optional[AudioChunkReadSession] = None, timestamps: Optional[list[float]] = None, caller: str = 'unknown') -> Optional[bytes]`

Strict spans prove coverage; uncertain timestamps retain main's exact merger.

Both policies share one bounded session. Exhaustion never changes policy.
