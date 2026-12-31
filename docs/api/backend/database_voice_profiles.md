# `database.voice_profiles`

<small>`database/voice_profiles.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/voice_profiles.py)</small>

Voice-profile preferences, tag-prompt pacing state, and owner voice confirmations.

**`OWNER_VOICE_CONFIRMATIONS_MAX`** = `5`

**`ANSWERED_PROMPT_RETENTION`** = `timedelta(days=7)`

**`_STATE_COLLECTION`** = `'speaker_tag_prompts'`

**`_STATE_DOCUMENT`** = `'state'`

**`IGNORED_VOICES_LIMIT`** = `200`


## Functions

### `as_utc(value: Any) -> Optional[datetime]`

### `get_voice_profile_settings(uid: str, *, firestore_client: Any = None) -> Dict[str, bool]`

### `get_voice_profile_context(uid: str, *, firestore_client: Any = None) -> Tuple[Dict[str, bool], bool]`

Settings plus whether the owner has a voiceprint, from one user-document read.

### `set_voice_profile_settings(uid: str, updates: Dict[str, bool], *, firestore_client: Any = None) -> None`

### `get_tag_prompt_state(uid: str, *, firestore_client: Any = None) -> Dict[str, Any]`

### `record_tag_prompts_shown(uid: str, now: datetime, *, firestore_client: Any = None) -> bool`

Stamp a shown set. Returns True when this was the first set ever shown.

### `mark_tag_prompts_empty(uid: str, now: datetime, *, firestore_client: Any = None) -> None`

Remember that nothing was worth asking, so repeated opens skip the 48h scan.

### `record_tag_prompts_dismissed(uid: str, now: datetime, *, firestore_client: Any = None) -> int`

Count a set closed without any answer. Returns the new streak length.

### `record_tag_prompt_answered(uid: str, prompt_id: str, now: datetime, *, firestore_client: Any = None) -> None`

### `answered_prompt_ids(state: Dict[str, Any], now: Optional[datetime] = None) -> set`

### `add_owner_voice_confirmation(uid: str, embedding: Sequence[float], pool: Callable[[List[List[float]]], List[float]], *, conversation_id: str, expected_receipt_generation: Optional[int] = None, segment_ids: Optional[List[str]] = None, card_generation: Optional[int] = None, firestore_client: Any = None) -> int`

Pool a confirmed owner clip into the owner's voiceprint in one transaction.

### `ignored_voices(state: Dict[str, Any]) -> List[Dict[str, Any]]`

Stored "Not a Person" markers, newest first.

### `ignored_voice_keys(state: Dict[str, Any]) -> set`

### `record_ignored_voice(uid: str, conversation_id: str, speaker_id: int, now: datetime, *, assignment_generation: Optional[int] = None, firestore_client: Any = None) -> None`

Remember a voice the user said is not a person (bounded, newest kept).

### `remove_ignored_voice(uid: str, conversation_id: str, speaker_id: int, prompt_ids: list, *, firestore_client: Any = None) -> bool`

Undo "Not a Person": drop the marker and forget those answered prompts so Omi may ask again.

### `clear_ignored_voices(uid: str, conversation_id: str, speaker_ids: List[int], *, assignment_generation: Optional[int] = None, firestore_client: Any = None) -> int`

Drop ignored-voice markers a newer positive assignment supersedes.

A later person/user assignment replaces the exclusion (the live sheet is
reversible by design), so the marker that keeps the voice listed under
Settings > Ignored Voices must not outlive the decision it recorded.

Like the record path, the clear is fenced by assignment generation: a
delayed clear from an older positive request must not remove a marker a
newer decision recorded, or the voice would silently leave Settings >
Ignored Voices and could no longer be restored from there.

## Internal functions

### `_client(firestore_client: Any = None) -> Any`

### `_resolve_settings(data: Dict[str, Any]) -> Dict[str, bool]`

### `_state_ref(uid: str, firestore_client: Any = None) -> Any`

### `_pruned_answers(state: Dict[str, Any], now: datetime) -> Dict[str, Any]`

### `_newer_superseding_decision(client: Any, transaction: Any, uid: str, conversation_id: str, speaker_id: int, generation: Optional[int]) -> bool`

True when a newer whole-voice decision already superseded this exclusion.

Mirrors ``manual_rejected_speakers`` semantics: a speaker-scoped decision
or a non-``segment_only`` segment decision at a newer generation unseats
the exclusion — a positive assignment, and equally a different rejection
kind (``not_me`` / ``not_person`` / an unnamed card answer), because the
ignored-voice marker exists only for ``not_a_person``. A ``segment_only``
(range) entry does not unseat a whole-voice decision.
