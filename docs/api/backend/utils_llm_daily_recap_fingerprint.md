# `utils.llm.daily_recap_fingerprint`

<small>`utils/llm/daily_recap_fingerprint.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/daily_recap_fingerprint.py)</small>

Daily recap idempotency follows input revisions, never the scheduler's date alone.

**`FINGERPRINT_FIELD`** = `'notes_input_fingerprint'`

**`_REVISION_FIELDS`** = `('revision', 'sync_content_revision', 'content_revision', 'updated_at', 'notes_llm_output_hash', 'discarded', 'content_k`

**`_CONTENT_FIELDS`** = `('structured', 'apps_results')`


## Functions

### `input_fingerprint(conversations: Sequence[Mapping[str, Any]], *, extra_revision_fields: Sequence[str] = ()) -> str`

IDs plus revisions; hash summary inputs as a safety net for legacy unversioned writes.

Raw transcripts never enter the digest. Order is immaterial. No fingerprint or
conversation identifiers are logged; only agree/disagree counters are emitted.
