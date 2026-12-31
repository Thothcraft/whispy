# `database.smart_merge_audit`

<small>`database/smart_merge_audit.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/smart_merge_audit.py)</small>

Content-free audit sibling for each smart-merge absorb (``users/{uid}/smart_merge_audit/{donor_id}``).

Written by ``database/smart_merge.absorb_conversation`` inside the absorb
transaction, so it is created only when an absorb committed: one sibling per
donor, never on a rejected or already-absorbed replay. It sits outside every
conversation cascade, so deleting the survivor (which purges its donors) keeps
the record that a merge happened; only the account wipe removes it. The
``expire_at`` field is set for a future Firestore TTL policy, which is not
activated.

Content-free means a closed projection of ids, enums and numbers: no
transcript, title, overview, ledger summary, prompt state hash or uid. Every
identifier must be a bounded, slash-free token; source, model, question version
and mode must match server-known values. Identifiers remain user-scoped metadata,
not anonymized data. Invalid projections are skipped rather than written.

Failure semantics (the merge decision never depends on the audit):

- ``CONVERSATION_SMART_MERGE_AUDIT_ENABLED`` off: zero extra reads or writes.
- A durable account-deletion marker, live destructive-operation gate, or
  malformed authority: absorb without the sibling (``skipped_gate``). Both
  authority documents are read in the transaction. The durable marker keeps
  blocking after a failed/completed wipe or a stale gate.
- An authority RPC or audit staging error: roll back, then re-read and re-plan
  in a fresh transaction with no audit I/O (``skipped_error``). A failed read
  can leave its transaction unusable; never continue on that transaction.
- A projection that fails validation: the absorb commits without the sibling
  (``skipped_invalid``).
- A commit failure aborts the whole transaction atomically, audit included,
  exactly like any other absorb commit failure.

**`AUDIT_COLLECTION`** = `'smart_merge_audit'`

**`AUDIT_VERSION`** = `1`

**`RETENTION_DAYS`** = `60`

**`WRITTEN`** = `'written'`

**`DISABLED`** = `'disabled'`

**`SKIPPED_GATE`** = `'skipped_gate'`

**`SKIPPED_INVALID`** = `'skipped_invalid'`

**`SKIPPED_ERROR`** = `'skipped_error'`

**`_TOKEN`** = `re.compile('[A-Za-z0-9_.:\\-]{1,128}')`

**`_DECISION_FLOATS`** = `('p_same', 'threshold', 'gap_seconds', 'speech_gap_seconds')`

**`_DECISION_ENUMS`** = `{'model': JEV_MODEL, 'question_version': QUESTION_VERSION, 'mode': SmartMergeMode.MERGE.value}`


## class `AuditUnavailable(RuntimeError)`

Audit I/O failed; roll back before retrying the absorb without an audit.

## Functions

### `audit_ref(client: Any, uid: str, donor_id: str) -> Any`

### `gate_skip(transaction: Any, client: Any, uid: str) -> Optional[str]`

Read phase: ``None`` when the sibling may be staged, else the skip outcome.

Two document reads when enabled, none when disabled. Must run before the
transaction's first write.

### `audit_record(*, donor_id: str, survivor_id: str, survivor_state: Mapping[str, Any], donor_update: Mapping[str, Any], source: Any) -> dict[str, Any]`

Closed projection of the committed absorb; raises ``ValueError`` on anything unexpected.

### `stage_audit(transaction: Any, client: Any, uid: str, *, donor_id: str, survivor_id: str, survivor_state: Mapping[str, Any], donor_update: Mapping[str, Any], source: Any) -> str`

Validate before staging; an I/O failure must roll back the transaction.

## Internal functions

### `_token(value: Any) -> str`

### `_number(value: Any) -> Optional[float]`
