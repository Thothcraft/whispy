# `database.smart_merge`

<small>`database/smart_merge.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/smart_merge.py)</small>

Storage for folding a finished conversation into its predecessor.

The only writer of ``smart_merge`` (survivor ledger/revision, donor marker) and
``smart_merge_decision``. The absorb transaction reuses the sync bridge's
redirect contract (``deleted`` + ``discarded`` + ``sync_merged_into`` on the
donor, ``sync_merged_from`` on the survivor), so every existing redirect reader
(owner detail reads, manual speaker assignment, deletion purge, list/count
filters) treats both kinds of donor alike.

Transcripts are decoded strictly and re-encoded with the conversation codec:
an unreadable blob aborts the transaction instead of becoming an empty list.
The deterministic policy is injected by the caller (``plan``), so this module
stays storage-only and every precondition is evaluated on rows read inside the
transaction.

**`SMART_MERGE_FIELD`** = `'smart_merge'`

**`DECISION_FIELD`** = `'smart_merge_decision'`

**`_CONVERSATIONS`** = `'conversations'`

**`_ALL_STATUSES`** = `('in_progress', 'processing', 'merging', 'completed', 'failed')`

**`_PRECEDING_FIELDS`** = `('id', 'created_at', 'started_at', 'finished_at', 'source', 'client_device_id', 'status', 'discarded', 'deleted', 'is_lo`

**`_UNSET`** = `object()`


## class `AbsorbResult`

Decorators: `dataclass(frozen=True)`

- **`outcome`** = `str`
- **`reason`** = `str`
- **`audit`** = `str`
- **`projected_size_bucket`** = `str | None`
- **`flattened_ancestor_count`** = `int`
- **`bridge`** = `dict | None`

## Functions

### `find_preceding_conversations(uid: str, *, source: str, created_before: datetime, limit: Optional[int] = None, discarded: bool = False, transaction: Any = None, firestore_client: Any = None, client_device_id: Optional[str] = None) -> list[dict[str, Any]]`

Newest-first rows of one source and discard flag created before ``created_before``.

Every status is requested so a busy immediate predecessor is seen (and
blocks the pair) instead of being skipped for an older row. Served by the
existing ``conversations_discarded_source_status_created`` index. ``None``
for ``limit`` runs the scan unbounded; ``transaction`` binds the stream to
that transaction's snapshot.

### `has_intervening_discarded(uid: str, survivor: Mapping[str, Any], donor: Mapping[str, Any], *, transaction: Any = None, firestore_client: Any = None) -> bool`

True when a discarded row of the donor's device partition spans the gap.

The gap is the open interval between the survivor's ``finished_at`` and
``max(donor.started_at, donor.created_at)``: the recorded gap plus the
wall-clock rescue gap a backward-drifting ``started_at`` would hide. A
discarded row blocks when its ``started_at``/``finished_at`` interval
intersects it; endpoint touches and rows wholly outside do not. The scan
runs unbounded on the registered preceding query with ``discarded=True``
and ``created_before=datetime.max``: speech times and ingestion times do
not align, so no creation-time bound may hide a delayed-ingest barrier. A
genuine own tombstone — deleted, redirecting into this survivor, ledgered
as its donor and listed in the survivor's own lineage — is a constituent
of the predecessor, not an independent discarded capture; every other
discarded row, deleted or not, counts. Rows whose interval bounds are not
datetimes are skipped — an unreadable tombstone cannot prove it crosses
the gap, and malformed endpoints make the pair itself fail the existing
gates first.

### `record_decision(uid: str, conversation_id: str, record: Mapping[str, Any], *, firestore_client: Any = None) -> bool`

Store the server-only decision record on a live (non-deleted) conversation.

### `absorb_conversation(uid: str, survivor_id: str, donor_id: str, *, expected_revision: int, plan: Plan, expected_survivor_sync_revision: Any = _UNSET, expected_donor_sync_revision: Any = _UNSET, last_fragment_id: Optional[str] = None, finalization_fence: tuple[str, int, int] | None = None, processing_owner: str | None = None, before_processing: bool = False, firestore_client: Any = None) -> AbsorbResult`

Atomically append the donor to the survivor and leave a redirect tombstone.

``plan`` re-applies the deterministic policy to the rows read here and
returns ``(reason, survivor_update, donor_update, ancestor_updates)``; a
reason rejects. With flatten enabled, every row in the ancestry union minus
the direct donor — the survivor's existing ancestry and the donor's
declared ancestry — is re-read in this same transaction before the audit
gate and any write, and ``ancestor_updates`` re-points each inherited
tombstone at the survivor.

``last_fragment_id`` names the survivor's newest-finished ledger fragment
when it is a different document (a donor tombstone). It is re-read inside
the transaction — reusing the flatten ancestry read when the fragment is
already in the union — strictly decoded, and handed to ``plan`` so the
wall-clock policy rechecks lineage against current data. ``None`` adds no
reads: the newest fragment is the survivor's own.

### `claim_survivor_refresh(uid: str, survivor_id: str, *, owner: str, now: datetime, lease_seconds: int, firestore_client: Any = None) -> Optional[int]`

Take the refresh lease for an owed survivor refresh; the revision to refresh, or ``None``.

### `release_survivor_refresh(uid: str, survivor_id: str, *, owner: str, firestore_client: Any = None) -> bool`

Drop the refresh lease after a failed refresh, only while ``owner`` still holds it.

### `checkpoint_survivor_processing(uid: str, survivor_id: str, *, owner: str, revision: int, sync_revision: Any, firestore_client: Any = None) -> bool`

Receipt the completed processing bundle before the independently retryable vector write.

### `complete_survivor_refresh(uid: str, survivor_id: str, *, owner: str, revision: int, firestore_client: Any = None) -> bool`

Record a persisted refresh of ``revision``; only the current lease owner may.

### `delegate_survivor_refresh(uid: str, survivor_id: str, *, revision: int, firestore_client: Any = None) -> bool`

Receipt a durable outbox handoff, without claiming any processing completed.

## Internal functions

### `_collection(client: Any, uid: str) -> Any`

### `_epoch(value: Any) -> Optional[float]`

### `_is_own_tombstone(row: Mapping[str, Any], survivor: Mapping[str, Any]) -> bool`

A deleted donor already absorbed into this survivor, proven by lineage.

Requires the redirect marker, the donor ledger entry and membership in the
survivor's own fragment ledger or ``sync_merged_from`` set; a bare
``smart_merge.survivor_id`` claim without lineage proof does not exempt.

### `_decode_row(uid: str, raw: Mapping[str, Any]) -> tuple[dict[str, Any], list[Any]]`
