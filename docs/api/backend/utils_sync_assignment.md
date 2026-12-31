# `utils.sync.assignment`

<small>`utils/sync/assignment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/assignment.py)</small>

Atomic sync intake and conservative, speaker-independent relevance policy.

The assignment index contains only interval metadata, never transcript text.
Firestore retries the whole read/append/write operation on contention. There is
no expiring lock that lets a late worker overwrite a newer transcript.

**`_T`** = `TypeVar('_T')`

**`SYNC_CONVERSATION_BYTE_BUDGET`** = `FIRESTORE_MAX_DOCUMENT_BYTES - 124 * 1024`


## class `SyncAssignmentDiscoveryRequired(Exception)`

Restart read-only target rerouting with bounded live metadata hints.

## class `_SizeRollover` *(internal)*

Decorators: `dataclass`

- **`trigger`** = `str | None`
- **`payload`** = `dict | None`
- **`cid`** = `str | None`

## class `_Plan(NamedTuple)` *(internal)*

One complete, unwritten assignment: what the transaction would commit.

- **`canonical`** = `str`
- **`matched`** = `dict[str, dict]`
- **`result`** = `dict`
- **`created`** = `bool`
- **`survivors`** = `list[dict]`
- **`kept`** = `tuple[int, ...]`
- **`donor_updates`** = `dict[str, dict]`
- **`absorption_bytes`** = `int`
- **`payload`** = `dict`
- **`ancestor_updates`** = `dict[str, dict]`
- **`estimated_bytes`** = `int`
- **`bridge`** = `dict | None`
- **`append_stats`** = `dict | None`
- **`custody_updates`** = `dict[str, dict] | None`

### `grows(self) -> bool`

`@property`

Whether the write adds speech or absorbs another conversation.

## Functions

### `capture_mismatch(left: dict, right: dict, uid: str | None = None) -> str`

Which partition fields differ, using fixed tokens and no field values.

Legacy checks match ``compatible_capture``. Serving also requires equality
of explicit capture keys; two locked captures still match.

### `needs_fragment_review(segments: list[dict]) -> bool`

Whether the deterministic relevance rules discard this transcript outright.

Speaker IDs, profiles, and is_user are intentionally not consulted. Even a
false positive keeps a recoverable transcript, and subsequent content is assessed
over the entire merged recording, allowing automatic promotion. Everything
the rules cannot settle stays ``keep`` here and is assessed by the
relevance step when the sync pipeline processes it.

### `fragment_rule(segments: list[dict]) -> tuple[Optional[str], str]`

### `interval_matches(row: dict, incoming: dict) -> bool`

### `auto_mergeable(row: dict) -> bool`

Only unattended sync rows may donate content or change visible identity.

Explicit live targets retain their identity. Shared/curated/photo-bearing records
remain intact rather than exposing private donors or orphaning user edits.

### `assign_in_transaction(transaction: 'firestore_transaction.Transaction', user_ref: 'DocumentReference', incoming: dict, *, candidate_id: Optional[str] = None, target_id: Optional[str] = None, decode: Callable[[dict], dict], encode: Callable[[dict], dict], invalidate: Callable[[dict], None], full_ids: frozenset[str] = frozenset(), live_candidate_ids: tuple[str, ...] = (), absorbed: list[str] | None = None, live_lookup_complete: bool = False, live_lookup_incomplete_reason: str | None = None, discover_on_reroute: bool = False, record_obligations: Callable[[], tuple[dict, ...]] | None = None, absorb_contained_processed_donor: bool = False) -> tuple[dict, bool, list[dict]]`

Production transaction body; injected codecs preserve encryption in adapters.

``absorbed`` (optional, filled in place) receives the conversations this
plan newly turns into redirect donors, unlike the cumulative
``sync_merged_from`` lineage.

The user-level index document is read AND written by every intake, including
the empty-index case. Concurrent jobs cannot both commit an absent target.
The outside legacy lookup is only a hint; all documents are reread here.

``full_ids`` names conversations a previous attempt proved cannot grow (the
commit hit Firestore's document-size limit). They and any canonical whose
write is estimated above ``SYNC_CONVERSATION_BYTE_BUDGET`` are left
untouched: the chunk's new speech goes to another conversation instead.

``absorb_contained_processed_donor`` is the bridge's narrow exception to the
processed-donor protection: the donor may be absorbed only when its recorded
span is fully inside the explicit target's. The transaction re-reads both
rows and refuses the whole assignment when that proof no longer holds, so a
late append can never turn a partial overlap into a merge.

### `size_limited_conversation(error: BaseException, canonical: Optional[str]) -> tuple[Optional[str], str]`

``(conversation id that cannot grow, bounded doc kind)`` for a size-limit commit rejection.

Only a conversation can be routed around: the one the message names (the
canonical, or a donor whose redirect write was rejected), or the attempted
canonical when the message names no document. An index document yields no
id, so that failure stands. The kind is stamped on the error for the
pipeline's ``sync_persistence_exception`` line; ids and paths are never logged.

### `run_with_size_limit_backstop(run: Callable[[frozenset[str]], _T], attempted_canonical: Callable[[], Optional[str]]) -> _T`

Run the assignment transaction; after a size-limit rejection, retry exactly once.

``run(full_ids)`` runs one complete transaction. The retry marks the
rejected conversation full, so ``assign_in_transaction`` re-plans without
it and re-runs every fence; an identical later retry finds the rollover row
by interval and deduplicates. A second rejection is raised unchanged and
counts as a strike exactly as before.

## Internal functions

### `_flatten_rejected(reason: str) -> SyncAssignmentConflict`

### `_smart_merge_lineage(row: dict | None) -> bool`

### `_omit_unchanged_authority_fields(payload: dict, current: dict) -> None`

Drop authority fields the update would rewrite with the value already stored.

``current`` is this transaction's read of the row, so an omitted field is
still the committed value (a concurrent change aborts the transaction).
An update replaces only the fields it names, so the stored document is
identical; the batch-privacy fence then rotates the owner's token only for
a real authority change. A field absent from the row is never omitted:
absent consent means enabled, which an explicit value may change.

### `_donor_redirect_patch(row: dict, canonical: str) -> dict`

### `_stored_document_bytes(reference: Any, payload: dict, current: dict | None, invalidate: Callable[[dict], None]) -> int`

Estimated size of the canonical document after this write commits.

A create stores the payload; an update replaces the named top-level fields
of the stored (encoded) row and removes the invalidated projection fields.

### `_run_size_backstop(run: Callable[[frozenset[str]], _T], attempted_canonical: Callable[[], Optional[str]]) -> _T`
