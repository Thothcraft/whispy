# `utils.speaker_tag_prompts.clips`

<small>`utils/speaker_tag_prompts/clips.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_tag_prompts/clips.py)</small>

Cut a short clip of a conversation's stored audio.

Audio exists only for conversations recorded with private cloud sync on; the
chunks live beside the conversation and are listed by ``audio_files``. Times
are seconds from ``conversation.started_at`` (``created_at`` when absent), the
same frame as transcript segments.

For audio-timeline v2 conversations the clip window must be *covered*: the
union of validated ``chunk_spans`` must contain it (1 ms tolerance). A known
uncovered window returns None — never a clip of the wrong audio. Legacy
conversations use strict authoritative spans or main timing behavior for
uncertain chunks/batches; text verification still guards original clock drift.

**`CLIP_SAMPLE_RATE`** = `16000`

**`MAX_CLIP_REQUEST_SECONDS`** = `12.0`


## Functions

### `v2_relevant_timestamps(conversation: Mapping[str, Any], abs_start: float, abs_end: float) -> List[float]`

Chunk timestamps whose validated span intersects the clip window.

### `conversation_clip_pcm(uid: str, conversation: Mapping[str, Any], start: float, end: float, sample_rate: int = CLIP_SAMPLE_RATE, *, caller: str = 'preview', prefer_capture: bool = False) -> Optional[bytes]`

PCM16 mono for ``[start, end)``, or None when no stored audio covers it.

``prefer_capture`` cuts where the live receiver heard the window instead of at the
legacy origin; callers use it only as a retry and keep their transcript verification.

### `trim_pcm16(pcm: bytes, sample_rate: int, start: float, end: float) -> bytes`

Sample-accurate cut of PCM16 mono: two bytes per sample, so the cut is byte arithmetic.

### `pcm_to_wav(pcm: bytes, sample_rate: int = CLIP_SAMPLE_RATE) -> bytes`

## Internal functions

### `_chunk_timestamps(conversation: Mapping[str, Any]) -> List[float]`
