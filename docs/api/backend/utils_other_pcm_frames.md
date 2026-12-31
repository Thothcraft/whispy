# `utils.other.pcm_frames`

<small>`utils/other/pcm_frames.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/pcm_frames.py)</small>

PCM16 alignment shared by stored chunk decoders.

**`_PCM16_FRAME_BYTES`** = `2`


## Functions

### `align_pcm16_frames(pcm_data: bytes, source: str) -> bytes`

Drop a trailing partial PCM16 sample so decoded chunks stay frame-aligned.

A chunk stored truncated mid-sample (interrupted upload) makes every later
chunk in the merge byte-misaligned and leaves the merged buffer an odd byte
count, which pydub rejects with a deterministic ValueError. The audio-merge
Cloud Task retried that unretryable error to exhaustion and then marked
playback permanently unavailable, losing the artifact for the conversation.
Trimming the partial sample costs 1/32000s and keeps the merge buildable.
