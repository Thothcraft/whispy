# `database.speaker_profile_authority`

<small>`database/speaker_profile_authority.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/speaker_profile_authority.py)</small>

Publication-time source fences for slow voice teaching (person and owner).

## Functions

### `current_source(transaction: Any, user_ref: Any, uid: str, conversation_id: str, generation: Optional[int]) -> Optional[Tuple[List[Mapping[str, Any]], Mapping[str, Any]]]`

The conversation's (segments, receipt) as of this transaction, or None when it may no longer teach.

### `person_teaching_authorized(transaction: Any, user_ref: Any, person_id: str, uid: str, conversation_id: str, segment_ids: Sequence[str], generation: Optional[int]) -> bool`

### `owner_teaching_authorized(transaction: Any, user_ref: Any, uid: str, conversation_id: str, segment_ids: Optional[Sequence[str]], generation: Optional[int], card_generation: Optional[int] = None) -> bool`
