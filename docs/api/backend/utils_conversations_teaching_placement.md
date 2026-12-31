# `utils.conversations.teaching_placement`

<small>`utils/conversations/teaching_placement.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/teaching_placement.py)</small>

Teaching-only bounded recovery when stored times miss the audio.

When a teaching clip cut at the provisional position fails transcript
verification with ``text_mismatch``, the labeled words may still exist in the
stored audio at a shifted position. This module searches a bounded
neighbourhood around the provisional window — at most
``TEXT_SEARCH_PAD_SECONDS`` on each side, never more than
``TEXT_SEARCH_MAX_SECONDS`` of audio — with one extra transcription, anchors
the expected words by their word-level timestamps, re-cuts there, and re-runs
the unchanged verification gate (0.9 containment, dominant speaker) once.

This is recovery of *placement* only: it grants no acoustic or speaker
authority. Disabled by default behind ``SPEAKER_TEACHING_TEXT_PLACEMENT``
because a locally cached-word proxy is not deployed STT evidence; the runtime
setting is documentation-level, no deploy config changes.

Outcome accounting: ``omi_speaker_placement_search_total{outcome}`` uses the
bounded labels disabled/not_eligible/no_audio/transcription_failed/
unsupported_word_times/text_anchor_missing/ambiguous_text_anchor/
rejected_quality/recovered; the seconds counter measures audio actually
submitted to the STT calls. No ids or text enter logs or labels.

**`OMI_SPEAKER_PLACEMENT_SEARCH_TOTAL`** = `Counter('omi_speaker_placement_search_total', 'Bounded teaching text placement attempts.', ['outcome'])`

**`OMI_SPEAKER_CAPTURE_RETRY_TOTAL`** = `Counter('omi_speaker_capture_retry_total', 'Teaching attempts retried at the receiver capture window after the legacy po`

**`OMI_SPEAKER_PLACEMENT_SEARCH_AUDIO_SECONDS`** = `Counter('omi_speaker_placement_search_audio_seconds_total', 'Additional audio submitted for teaching placement.')`

**`_FEATURE_FLAG`** = `'SPEAKER_TEACHING_TEXT_PLACEMENT'`

**`_MAX_PIECE_SECONDS`** = `12.0`


## Functions

### `async recover_teaching_clip(uid: str, conversation: Mapping[str, Any], start: float, end: float, expected_text: str, language: Optional[str], sample_rate: int = 16000, *, session: Optional[AudioChunkReadSession] = None, anchor_offset: float = 0.0) -> Optional[Tuple[bytes, str]]`

Re-cut a mis-verified teaching clip where its words actually are, or None.

## Internal functions

### `_feature_enabled() -> bool`

### `_chunk_timestamps(conversation: Mapping[str, Any]) -> list`

### `_has_unplaced_overlap(conversation: Mapping[str, Any], start: float, end: float) -> bool`
