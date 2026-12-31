# `database.document_ids`

<small>`database/document_ids.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/document_ids.py)</small>

Deterministic Firestore document id helpers.

Keep natural-key seed construction in one low-dependency module so database
callers do not hand-roll subtly different id formats.

## Functions

### `document_id_from_seed(seed: str) -> str`

Return a stable UUIDv4-shaped document id for a natural-key seed.

### `system_folder_doc_id(uid: str, category_mapping: str) -> str`

Stable id for a user's built-in system folder category.

### `calendar_meeting_doc_id(uid: str, calendar_source: str, calendar_event_id: str) -> str`

Stable id for a meeting from an external calendar provider.

The current API exposes `calendar_source` and `calendar_event_id` as the
available provider uniqueness dimensions. If provider account/calendar ids
are added later, extend this helper rather than adding call-site seed logic.
