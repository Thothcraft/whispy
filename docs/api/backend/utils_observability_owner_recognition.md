# `utils.observability.owner_recognition`

<small>`utils/observability/owner_recognition.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/owner_recognition.py)</small>

Per-conversation owner-recognition outcomes and live matcher decisions.

Counters use closed label sets only. User ids and conversation ids stay on the
``owner_recognition_outcome`` log line, never on a metric label. Registration
reuses an existing collector so a harness reload does not create a duplicate
timeseries.

**`MIN_SPEECH_SECONDS`** = `SPEAKER_MATCH_MIN_EVIDENCE_SECONDS`

**`SURFACES`** = `frozenset({'live', 'sync', 'desktop', 'other'})`

**`OUTCOMES`** = `frozenset({'owner_identified', 'no_owner_profile', 'owner_not_identified', 'single_speaker_all_owner', 'too_little_speec`

**`_IDENTIFIED`** = `frozenset({'owner_identified', 'single_speaker_all_owner'})`

**`_SOURCE_VALUES`** = `frozenset((item.value for item in ConversationSource))`

**`_OTHER_SOURCES`** = `frozenset({'workflow', 'external_integration', 'screenpipe', 'sdcard', 'unknown'})`

**`_SYNC_PREFIXES`** = `('sync:', 'legacy-conversation:')`

**`_RESOLUTION_STATUS`** = `frozenset({'resolved', 'capture', 'unavailable'})`

**`_TARGETS`** = `frozenset({'owner', 'person'})`

**`_LIVE_DECISIONS`** = `frozenset({'accepted', 'rejected', 'ambiguous', 'pending'})`

**`_CARRIED`** = `frozenset({'manual', 'automatic', 'none'})`

**`_ROLLOVER_REASONS`** = `frozenset({'manual', 'manual_not_copied', 'non_owner', 'no_scope', 'donor_unavailable', 'donor_ineligible', 'donor_autho`

**`_PROCESSED_TRIGGERS`** = `frozenset((item.value for item in ProcessingTrigger))`

**`OWNER_RECOGNITION_CONVERSATIONS`** = `_owner_recognition_conversations()`

**`OWNER_RECOGNITION_OWNER_SHARE`** = `_owner_recognition_owner_share()`

**`LIVE_SPEAKER_DECISIONS`** = `_live_speaker_decisions()`

**`LIVE_SPEAKER_ROLLOVER`** = `_live_speaker_rollover()`

**`OWNER_RECONNECT`** = `_reconnect_counter()`

**`_RECONNECT_REASONS`** = `frozenset({'lookup', 'no_device', 'absent', 'corrupt', 'unavailable', 'expired_or_profile', 'donor_authority', 'acoustic`

**`OWNER_IDENTITY_REPAIR`** = `_owner_identity_repair()`

**`IDENTITY_VALUES`** = `('owner', 'known_person', 'unknown')`

**`AVAILABILITY_MEASURES`** = `('segments', 'segment_seconds', 'words', 'word_seconds', 'word_time_segments')`

**`IDENTITY_AVAILABILITY`** = `_identity_availability()`


## class `SpeechStats`

Decorators: `dataclass(frozen=True)`

- **`total_seconds`** = `float`
- **`owner_seconds`** = `float`
- **`speech_segments`** = `int`
- **`owner_segments`** = `int`
- **`distinct_speakers`** = `int`

### `owner_share(self) -> float`

`@property`

## class `IdentityAvailability(Collector)`

### `__init__(self)`

### `describe(self)`

### `publish(self, shards, *, observed_at)`

### `collect(self)`

## Functions

### `record_owner_reconnect(outcome: str, reason: str) -> None`

### `record_owner_identity_repair(before: Mapping[str, Any], after: Mapping[str, Any]) -> None`

Observe readable transaction snapshots after CAS; unchanged identities emit nothing.

### `speech_stats(conversation: Any) -> SpeechStats`

### `source_label(conversation: Any) -> str`

### `surface_label(conversation: Any) -> str`

live, sync, desktop, or other.

Desktop source wins. Otherwise a ``sync:`` or ``legacy-conversation:`` scope
is sync, and any other scope is live (a mixed conversation counts as live).
With no scopes, device sources are live and non-capture sources are other.

### `classify_owner_recognition(stats: SpeechStats, *, owner_profile_present: Optional[bool]) -> Optional[str]`

One closed outcome, or None when the profile lookup failed and we would have to guess.

### `owner_recognition_needs_profile(conversation: Any) -> bool`

True only when no segment is the owner and there is enough speech to judge.

### `lookup_owner_voiceprint(uid: str, *, read_embedding: Callable[[str], Any]) -> Optional[bool]`

Whether the account has an owner voiceprint. None means the read failed.

### `owner_recognition_already_observed(conversation: Any, *, is_reprocess: bool, trigger: ProcessingTrigger, prior_relevance_decision: Any = None) -> bool`

Whether this call would be a second observation of the same conversation.

Sync intake persists ``status=completed`` before the first ``SYNC_UPDATE``,
and clears ``discarded`` when later speech promotes a fragment. Completed
status is intake's, not an observation. A previous ``process_conversation``
pass stores ``relevance_decision.trigger`` as a processing trigger; intake
stores ``sync_intake`` or nothing, and promotion deletes a rule discard.

### `emit_finalized_owner_recognition(conversation: Any, *, uid: str, already_observed: bool, owner_profile_present: Optional[bool]) -> Optional[str]`

Count one finalized transcript. An already-enriched row does not count again.

Returns the outcome when the counter moved.

### `record_live_speaker_decision(target: str, decision: str) -> None`

### `pending_decision_target(*, owner_enrolled: bool) -> str`

Pending evidence has no winner yet. The enrolled owner is the target when that print is loaded.

### `live_decision_labels(decision: SpeakerMatchDecision, *, owner_enrolled: bool) -> tuple[str, str]`

### `record_live_speaker_rollover(mappings: Mapping[int, Any], origins: Mapping[int, str], carried_speaker_ids: Optional[set[int]], reasons: Optional[Mapping[int, str]] = None) -> None`

Count the prior mappings after manual and automatic carry have been decided.

``carried_speaker_ids`` includes receipt ids and validated automatic ids. None is the
unreported case: a manual origin counts as carried and every automatic
mapping as dropped. The live rollover path does not use None; it passes the
receipt set, including an empty one when nobody was copied.

### `identity_availability_snapshot(conversation)`

## Internal functions

### `_owner_recognition_conversations() -> Counter`

### `_owner_recognition_owner_share() -> Histogram`

### `_live_speaker_decisions() -> Counter`

### `_live_speaker_rollover() -> Counter`

### `_owner_identity_repair() -> Counter`

### `_reconnect_counter() -> Counter`

### `_field(record: Any, name: str) -> Any`

### `_segments(conversation: Any) -> list[Any]`

### `_duration(segment: Any) -> float`

### `_resolution_status(conversation: Any) -> str`

### `_log_outcome(conversation: Any, *, uid: str, surface: str, source: str, outcome: str, stats: SpeechStats, counted: bool) -> None`

### `_relevance_trigger(decision: Any) -> Optional[str]`

### `_status_value(conversation: Any) -> Optional[str]`

### `_enriched_or_terminal(conversation: Any) -> bool`

True when an earlier pass already enriched this row or stored a free-tier terminal.

The deterministic minimum leaves overview, sections, action items, and events
empty, so ``structured_is_rich`` is false until enrichment. A bare minimum
sets ``processing_state``. ``client_processing`` is not that evidence:
ingress can attach a projection to a deferred, still-processing row whose
capture never emitted.

### `_identity_availability() -> IdentityAvailability`
