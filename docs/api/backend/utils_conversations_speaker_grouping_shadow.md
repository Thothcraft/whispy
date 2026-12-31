# `utils.conversations.speaker_grouping_shadow`

<small>`utils/conversations/speaker_grouping_shadow.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/speaker_grouping_shadow.py)</small>

Bounded cached-vector alternatives and content-free comparison receipts.

No I/O or models: persistence uses always-encrypted sidecars in the existing write.
The caller owns profile admission, the incumbent and final transcript publication.

**`MAX_SEGMENTS`** = `256`

**`MAX_SECONDS`** = `0.3`

**`OUTCOMES`** = `frozenset({'owner_same', 'owner_gained', 'owner_lost', 'owner_changed_segments', 'mixed_proxy', 'incumbent_mixed_proxy',`

**`SHADOW_TOTAL`** = `_shadow_counter()`


## Functions

### `count(variant: str, outcome: str, amount: int = 1) -> None`

### `decisions_for(conversation: Conversation, resolution: SpeakerResolution, receipt: Mapping[str, Any]) -> dict[str, str]`

### `compare_and_select(uid: str, conversation: Conversation, incumbent: SpeakerResolution, vectors: Mapping[str, Any], *, manual_speakers: Mapping[int, Identity], voiceprints: Mapping[str, Any], embedding_seconds: Mapping[str, float], abstained_segment_ids: set[str], receipt: Mapping[str, Any]) -> SpeakerResolution`

Failures cannot escape into finalization or replace the incumbent.

### `record_correction(raw: Mapping[str, Any], resolved: list[str]) -> None`

Score committed edits against the predictions frozen before the edit.

This runs after the existing assignment transaction; it never teaches or
modifies a receipt and counts only explicitly selected surviving segments.

## Internal functions

### `_shadow_counter() -> Counter`

### `_proxies(segments: list[TranscriptSegment], resolution: SpeakerResolution, keys: Mapping[str, tuple[str, int]], vectors: Mapping[str, Any], seconds: Mapping[str, float], prints: Mapping[str, Any]) -> tuple[int, int]`
