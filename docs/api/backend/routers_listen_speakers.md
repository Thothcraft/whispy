# `routers.listen.speakers`

<small>`routers/listen/speakers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/speakers.py)</small>

Speaker assignment state and embedding matching for listen sessions.

**`MAX_SPEAKER_VOICES`** = `128`

**`MAX_VOICE_EMBEDDING_ATTEMPTS`** = `12`

**`SOCKET_EMBEDDING_BURST`** = `16`

**`SOCKET_EMBEDDING_REFILL_PER_SECOND`** = `240 / 3600`

**`MAX_OWNER_FAILED_LOADS`** = `8`

**`MAX_OWNER_PROFILE_RETRIES`** = `7`

**`MAX_OWNER_AUDIO_REPAIRS`** = `3`

**`SPEAKER_ID_EXIT_REASONS`** = `frozenset({'window_outside_buffer', 'segment_shorter_than_minimum', 'no_fresh_audio', 'window_shorter_than_minimum', 'no`


## class `FinalSpeakerAuthority`

Decorators: `dataclass(frozen=True)`

- **`roster`** = `tuple[bool, set[tuple[str, int]]]`
- **`receipt`** = `Mapping[str, Any]`
- **`rollover_donor_receipt`** = `Optional[dict]`
- **`unavailable`** = `bool`

### `owner_reserved(self) -> bool`

`@property`

## class `SpeakerMatcher`

### `__init__(self, host: Any)`

### `note_rollover_carry(self, carried_speaker_ids: set[int]) -> None`

Manual receipt ids copied by this rollover; automatic ids join after validation.

### `async refresh_for_conversation(self, conversation_id: str, *, owner_carry_scope: Optional[str] = None, owner_carry_donor: Optional[Mapping] = None) -> None`

### `async resolve_owner_name(self) -> Optional[str]`

The account owner's first name, resolved at most once per session.

Resolved when an owner embedding or a textual introduction needs it.
A failure leaves the veto off rather than failing the session.

### `async named_speakers_allowed(self) -> bool`

One subscription read per conversation; rotation/reconnect observes plan changes.

### `async load_and_run(self) -> None`

### `observe_segment(self, speaker_id: int, scope: str, segment_id: str) -> None`

### `async match(self, speaker_id: int, segment: dict[str, Any]) -> None`

`@diagnostics.observe_match`

### `async refresh_enrollment_authority(self) -> None`

### `retire_excluded_voice(self, voice: int) -> None`

Retire the full matcher state for a receipt-excluded voice.

Socket receipt handling (ListenReceiver._handle_speaker_assigned) calls
this when a winning whole-voice rejection (e.g. ``not_a_person``)
supersedes prior inference: popping ``speaker_to_person`` alone would
leave ``_mapping_origin`` 'manual' behind, blocking future automatic
matches for a restored voice until the matcher resets at a
conversation boundary.

### `async drain(self, *, timeout: float, label: str) -> None`

### `clear(self) -> None`

**Internal methods**

### `_release_rollover_attempts(self, retained: Mapping[int, int], carried: set[int]) -> None`

### `async _load_profiles(self, *, owner_only: bool = False) -> None`

### `async _reevaluate_loaded_owner(self) -> bool`

A taught/recovered owner can use retained evidence after model quota exhaustion.

### `_record_collapse(self) -> None`

### `_session_log_id(self) -> Any`

Recording session id for speaker-ID log attribution; never the uid.

### `_record_exit(self, reason: str, speaker_id: int) -> None`

### `_record_budget_exit(self, cap: str, speaker_id: int, segment: Optional[dict[str, Any]]) -> None`

### `async _recover_person_embedding(self, person: Dict[str, Any]) -> Optional[Any]`

Rebuild a taught person's missing embedding from their stored samples.

The teach path extracts the embedding inside a try/except that only logs, so a
failed extraction leaves a person holding samples with no embedding, and nothing
ever recomputes it. That person is then skipped here on every later session and
can never be matched no matter how many times the user teaches them (#10434) —
while the user's own profile self-heals through exactly this fallback above.

Only reached for `speech_samples_version >= 3` samples, which already passed
verify_and_transcribe_sample when they were stored, so this restores a lost
embedding without reopening the quality gate that deliberately drops bad samples.

### `_drop_reason(self, generation: int, conversation_id: Optional[str], speaker_id: int) -> Optional[str]`

Why this in-flight detection can no longer produce a decision, if it can't.

### `_admit_voice(self, speaker_id: int) -> Optional[asyncio.Lock]`

### `_reserve_embedding(self, speaker_id: int, *, segment: Optional[dict[str, Any]] = None, recovery_audio: bool = False) -> bool`

Reserve synchronously before any await; failed requests spend tokens too.

### `async _drop_rejected_mapping(self, speaker_id: int, segment: dict[str, Any], generation: int, conversation_id: Optional[str]) -> None`

A mapped voice the receipt rejects must stop emitting its stale label.

### `_evidence_decision(self, voice: int, centroid: Any, distances: Dict[str, float], *, qualified_owner: bool = False) -> SpeakerMatchDecision`

### `async _final_authority(self, receipt: Mapping[str, Any], *, include_short: bool = False, receipt_unavailable: bool = False, rollover_donor: Optional[str] = None) -> FinalSpeakerAuthority`

### `_allow_authority_publication(self, authority: FinalSpeakerAuthority, *, speaker_id: Optional[int] = None, segment_id: Optional[str] = None) -> bool`

One gate for manual, automatic, carried and shortened publications.

An unavailable final read grants only the independently known negative
authority. Apply those retractions, then stop before identity or cache
publication; an earlier positive receipt cannot authorize either.
Callers must fence the matcher generation before entering this gate.

### `_rebuild_voice_decisions(self, authority: tuple[bool, set[tuple[str, int]]]) -> set[int]`

Recompute the current roster after the final authority await, without yielding.

### `_retract_rejected_voice(self, voice: int, segment_id: Optional[str]) -> None`

### `_manual_voice_decision(self, receipt: Mapping, speaker_id: int, *, scope: Optional[str] = None) -> Optional[Mapping]`

### `async _match_unmapped(self, speaker_id: int, segment: dict[str, Any], generation: int, conversation_id: Optional[str]) -> None`

### `async _extract_query(self, pcm: bytes) -> Any`

`@diagnostics.observe_query`

### `_publish_decisions(self, decisions: Mapping[int, SpeakerMatchDecision]) -> None`

### `_record_match_score(self, voice: int, decision: SpeakerMatchDecision, outcome: Optional[str] = None, manual: Optional[Mapping] = None, *, distances: Optional[Mapping[str, float]] = None, scope: Optional[str] = None) -> None`

### `_offer_pinned_suggestion(self, voice: int, result: SpeakerMatchDecision, pinned: set, segment_id: str, assigned: set) -> None`

Pinned prior: record what this unmatched voice resembles; ask about a pinned near-miss.

Never labels: the event carries an empty person_id, which every client treats as a
suggestion only, plus ``suggested_person_id`` for clients that can show who.

### `_provider_epoch_evidence_seconds(self) -> Dict[int, float]`

### `_provider_epoch_voice_groups(self) -> Dict[int, int]`

## Internal functions

### `_read_file(path: str) -> bytes`
