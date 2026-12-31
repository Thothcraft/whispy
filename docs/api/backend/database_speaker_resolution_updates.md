# `database.speaker_resolution_updates`

<small>`database/speaker_resolution_updates.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/speaker_resolution_updates.py)</small>

Revision-fenced identity-only persistence after late capture audio arrives.

## Functions

### `persist_speaker_resolution_if_current(uid: str, conversation_data: dict, *, expected_updated_at, on_committed_identity: Optional[Callable[[dict, dict], None]] = None, on_outcome: Optional[Callable[[str, str], None]] = None) -> bool`

Identity-only commit: refuse every intervening write, including manual edits.

No lifecycle, summary, task, or processing admission is owned by this path.
Protection is copied from the read snapshot and a migration defeats its CAS.
