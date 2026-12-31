# `utils.ignored_voice_markers`

<small>`utils/ignored_voice_markers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/ignored_voice_markers.py)</small>

Ignored-voice marker reconciliation shared by every manual speaker writer.

Live-sheet exclusions, reject-route answers, and tag-prompt answers all write
the same ignored-voice marker, and a later positive assignment replaces an
exclusion (the live sheet is reversible by design). Two writers used to own
their own copies of that bookkeeping; keeping them in sync is exactly how a
tag-prompt ``Me``/person answer could leave a positively assigned voice
listed under Settings > Ignored Voices. Both paths now call these helpers so
marker accounting rides the same rules everywhere.

## Functions

### `record_exclusion_markers(uid: str, conversation_id: str, raw: Mapping[str, Any], resolved: List[str], *, speaker_id: Optional[int], logger_: Optional[logging.Logger] = None, voice_profiles: Any = None) -> None`

Record ignored-voice markers for a committed ``not_a_person`` exclusion.

The assignment transaction has already committed the exclusion (prompt
suppression and no-teaching ride on the receipt); the marker only powers
Settings > Ignored Voices and restoration, so a persistence failure is
fail-open: log, emit fallback telemetry, and keep the committed edit
authoritative rather than reporting a saved decision as unsaved.

### `retire_exclusion_markers(uid: str, conversation_id: str, raw: Mapping[str, Any], resolved: List[str], *, speaker_id: Optional[int], logger_: Optional[logging.Logger] = None, voice_profiles: Any = None) -> None`

Retire ignored-voice markers a committed positive assignment supersedes.

Range-only entries (``segment_only``) do not unseat a whole-voice
rejection, so those assignments keep the marker restorable. Marker
retirement is post-commit bookkeeping: a failure must not report the saved
decision as unsaved, so log, emit fallback telemetry, and continue. A
stale marker is self-healing — the record path fences stale generations
and Settings > Ignored Voices restore remains available.
