# `utils.conversations.final_pass_remap`

<small>`utils/conversations/final_pass_remap.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/final_pass_remap.py)</small>

Fail-closed speaker-only promotion; stored text and annotations are immutable.

**`SPEAKER_FIELDS`** = `('speaker', 'speaker_id', 'speaker_id_scope', 'speaker_identity_status', 'is_user', 'person_id', 'speaker_label_source',`


## Functions

### `remap_final_record(old, new, receipt, structured, *, clock_offset, protect_legacy_owner = True) -> dict[str, Any]`
