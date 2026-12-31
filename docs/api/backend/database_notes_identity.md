# `database.notes_identity`

<small>`database/notes_identity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/notes_identity.py)</small>

Provisional people and the notes model's own bindings, committed with its note.

Only exact stored identifiers resolve people. This path writes no biometric
artifacts or teaching obligations. The current manual receipt remains authority.

## Functions

### `key(value: Any) -> str`

### `identifier_in_text(identifier: str, text: str) -> bool`

Require the complete asserted identifier, without extracting identities.

### `person_id_for(name: str, email: str) -> str`

### `emails_for(person: dict) -> set[str]`

### `identifier_retraction(person: dict, conversation_id: str) -> dict`

Remove only identifiers contributed by this note; retain other provenance.

### `stage_notes_identity(transaction, user_ref, write_data, existing, *, decode_segments, decode_receipt, encode)`

Read all referenced people before staging any writes. Return final segments.

Catalog IDs are from this user's bounded notes context read; documents are
re-read here so dismissals, rejections and concurrent manual edits win.
Deterministic exact-email/name IDs fence repeat creation without name parsing.

### `claim_late_evidence(transaction, conversation_ref, *, marker_at, fingerprint)`

One automatic notes refresh per conversation; explicit titles veto it.
