# `utils.observability.live_speaker_ordinals`

<small>`utils/observability/live_speaker_ordinals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/live_speaker_ordinals.py)</small>

Live per-session unnamed-speaker ordinal churn, observed once when a listen session closes.

#23533 defers a live ordinal until an unnamed voice holds MIN_EVIDENCE_SECONDS of
non-overlapping placed speech; before that floor the voice renders "Unknown
speaker" and mints no ordinal. This metric answers whether that deferral actually
reduced the consecutive "Speaker 4, 5, 6, 7, 8" lines seen live: how many distinct
visible unnamed ordinals one session still mints, and how many speaker scope/epoch
rotations (provider transitions, reconnect epochs) the session spent. Rotations
re-key the same humans and re-mint their ordinals, so the pair separates label
churn from real multi-speaker conversations.

Qualification mirrors ``utils.speakers.display.display_participants`` with
``defer_short_voices=True``: the same voice key ``(speaker_id_scope, speaker_id)``,
the same five-second union of placed speech, and a voice the session named (owner
or person identity) never mints an ordinal. This is display bookkeeping only; it
never feeds speaker decisions.

Labels: none. Never uid, session or conversation identifiers.

**`MAX_TRACKED_VOICES`** = `128`

**`MAX_VOICE_INTERVALS`** = `512`

**`OMI_LIVE_SPEAKER_ORDINALS_PER_SESSION`** = `Histogram('omi_live_speaker_ordinals_per_session', 'Distinct visible unnamed speaker ordinals one live listen session mi`

**`OMI_LIVE_SPEAKER_SCOPE_ROTATIONS_TOTAL`** = `Counter('omi_live_speaker_scope_rotations_total', 'Speaker scope/epoch rotations inside live listen sessions (provider t`


## class `LiveSpeakerOrdinalTracker`

Per-session ordinal ledger. Event-loop confined, like the collapse monitor.

Observe every final live segment (post scope-stamp and speaker-id assignment);
close once at session teardown. Unplaced or malformed spans add no speech
seconds, exactly like the display deferral's placement gate.

### `__init__(self, min_evidence_seconds: float = MIN_EVIDENCE_SECONDS) -> None`

### `observe(self, segment: Mapping[str, Any]) -> None`

### `note_named_voices(self, matcher: Any) -> None`

Fold the matcher's final voice-to-person map into the named set.

### `close(self) -> tuple[int, int]`

(minted unnamed ordinals, scope rotations) for the session; resets state.

## Functions

### `record_live_speaker_ordinals(tracker: Optional[LiveSpeakerOrdinalTracker], matcher: Any) -> Optional[tuple[int, int]]`

Observe one ended listen session; returns (ordinals, rotations). Never raises.

## Internal functions

### `_merge_interval(intervals: list[tuple[float, float]], span: tuple[float, float]) -> None`

Insert one span into a sorted, disjoint interval list, merging overlaps in place.
