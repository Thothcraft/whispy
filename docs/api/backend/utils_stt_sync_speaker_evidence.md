# `utils.stt.sync_speaker_evidence`

<small>`utils/stt/sync_speaker_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/sync_speaker_evidence.py)</small>

Bounded, distinct WAV evidence for batch enrollment verification.

**`SYNC_MIN_EVIDENCE_SECONDS`** = `1.0`

**`SYNC_CLIP_SECONDS`** = `10.0`


## class `SpeakerAudioEvidence`

Decorators: `dataclass(frozen=True)`

- **`clips`** = `list[tuple[bytes, float]]`
- **`available_seconds`** = `float`

## Functions

### `collect_speaker_audio(audio: bytes, intervals: Sequence[tuple[float, float]]) -> SpeakerAudioEvidence`

Pool longest distinct intervals into <=3 WAVs of <=10s each.

Clamp to real frames, union overlaps (never count a sample twice), then pack
longest intervals first. Short turns share a WAV without intervening silence.
This gives 4x2s one 8s query, while bounding payload and embedding calls. A
trailing sub-second remainder joins the previous clip by rebalancing frames.
