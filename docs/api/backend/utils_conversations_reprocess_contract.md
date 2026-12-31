# `utils.conversations.reprocess_contract`

<small>`utils/conversations/reprocess_contract.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/reprocess_contract.py)</small>

User-reprocess result contract (summary/template UX).

Always on for ``POST /v1/conversations/{id}/reprocess``:

- a reprocess that loses the processing claim to another writer answers 409
  ``conversation_processing_in_progress`` instead of a 200 that echoes the
  stale conversation;
- a user reprocess replaces only the selected app's result, keeping other
  apps' results behind it (the fresh result first, because released clients
  display the first non-empty ``apps_results`` entry). An app that fails or
  answers nothing never evicts the results already stored;
- ``source=omi`` asks for Omi's own notes: no preferred or suggested app runs;
- a template-only reprocess (explicit app, transcript unchanged since the
  stored memories/tasks/goals were derived) does not re-derive them, and a
  failed explicit app never rewrites tasks or goal progress.

An explicit app selection that produces no result retains the generic 500
processing failure used by production at graduation on 2026-11-09.

**`FIRST_PARTY_SUMMARY_SOURCE`** = `'omi'`

**`DERIVED_EFFECTS_TRANSCRIPT_FIELD`** = `'derived_effects_transcript_sha256'`


## Functions

### `derived_effects_transcript_digest(segments: Optional[Iterable[Any]]) -> str`
