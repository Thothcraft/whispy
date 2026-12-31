# `utils.live_speaker_suggestions`

<small>`utils/live_speaker_suggestions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/live_speaker_suggestions.py)</small>

Emit and reconcile live speaker suggestions without changing identity decisions.

## Functions

### `emit_speaker_suggestion(host: Any, speaker_id: int, person_id: str, person_name: str, segment_id: str, suggested_person_id: Optional[str] = None, *, retracted: bool = False) -> None`

### `reconcile_pinned_suggestion(matcher: Any, voice: int, result: SpeakerMatchDecision, pinned: set, segment_id: str, assigned: set) -> None`
