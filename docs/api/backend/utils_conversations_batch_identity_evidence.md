# `utils.conversations.batch_identity_evidence`

<small>`utils/conversations/batch_identity_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/batch_identity_evidence.py)</small>

Original staged-unit evidence for the existing sync-on batch linker.

Reconstruct projection membership on the pinned result clock, never on rebased
playback offsets. Per-label extraction replaces the sentence extraction path.
Only the existing encrypted conversation cache is written; no enrollment,
retention extension, whole-pass diarization or transcription is performed.

## class `BatchEvidence`

Decorators: `dataclass`

- **`vectors`** = `dict`
- **`seconds`** = `dict`
- **`validate`** = `Callable[[], None]`
- **`attempted`** = `int`
- **`successful`** = `int`
- **`cache_hits`** = `int`
- **`word_seconds`** = `dict`

## Functions

### `load(uid, conversation, deadline, *, cache, clip_seconds, extract, max_attempts, reason)`
