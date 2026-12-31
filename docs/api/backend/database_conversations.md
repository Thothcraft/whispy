# `database.conversations`

<small>`database/conversations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversations.py)</small>

Conversation document persistence: read/write codecs, transcript decode,
visibility, and revision-checked lifecycle writes.

Transcript and detail fields are encrypted at rest, so every read and write must
pass through the prepare/encode paths here; durable mutations are also the
fail-open Typesense projection choke point. Hard delete purges Firestore only --
external artifact cleanup belongs to orchestrators (backend/database/ARCHITECTURE.md,
backend/docs/storing-conversations.md).

**`ACTION_ITEMS_EDIT_REVISION`** = `'user_action_items_revision'`

**`EVENTS_EDIT_REVISION`** = `'user_events_revision'`

**`_LIFECYCLE_FIELDS`** = `frozenset({'status', 'discarded'})`

**`_SEARCH_INDEXED_FIELD_ROOTS`** = `frozenset({'structured', 'created_at', 'started_at', 'finished_at', 'geolocation'})`

**`_PUBLIC_TRANSCRIPT_MAX_STORED_BYTES`** = `256 * 1024`

**`_PUBLIC_TRANSCRIPT_MAX_DECODED_BYTES`** = `512 * 1024`

**`_PUBLIC_TRANSCRIPT_MAX_SEGMENTS`** = `4096`

**`_PUBLIC_TRANSCRIPT_MAX_SEGMENT_TEXT_CHARS`** = `24000`

**`_HIDDEN_ROW_PAGE_SKIP_CAP`** = `512`

**`_UNBUDGETED_HIDDEN_ROW_SKIP_CAP`** = `64`

**`TERMINAL_FAILURE_FAMILIES`** = `frozenset({'dead_letter', 'byok_abandoned', 'oversized', 'orphan_swept', 'deferred_retry'})`

**`TERMINAL_CLAIM_REFUSALS`** = `Counter('omi_conversation_terminal_claim_refusals_total', 'Committed processor content merges whose lifecycle status cha`

**`_TERMINAL_CLAIM_METRIC_LOCK`** = `Lock()`

**`CLIENT_PROCESSING_BIND_REPORT_KEY`** = `'_client_processing_bind_report'`

**`SHARE_EMAIL_CLAIM_TTL_SECONDS`** = `180`


## class `_PageFill` *(internal)*

Fill one page of visible rows from a newest-first query.

Hidden rows count against the cap (:data:`_HIDDEN_ROW_PAGE_SKIP_CAP` under a
request budget); visible rows
do not. ``consumed`` is the number of storage rows this page read past its
start (the raw-offset advance), and ``has_more`` says whether the scan
stopped before the end of the query. A budget cut keeps the honest prefix.

A page that fills to ``limit`` reports ``has_more`` without probing for a
next row, so a query that ends exactly on a page boundary costs the client
one extra request that returns an empty page. That is intended: a probe
would charge every full page one more read to save that rare request.

### `__init__(self, conversations_ref, *, limit, budget, visible)`

### `run(self, query, batch_limit)`

**Internal methods**

### `_run(self, query, batch_limit)`

## class `AudioFilesChanged(RuntimeError)`

A concurrent projection writer invalidated the pusher's cached inventory.

## class `BoundExtraUpdates(dict)`

Write payload plus whether a submitted projection survived this bind.

Callers that treat the return as a plain dict keep working. ``submitted_projection_bound``
is an attribute, not a Firestore key.

- **`submitted_projection_bound`** = `bool`

### `__init__(self, mapping: Mapping[str, Any], *, submitted_projection_bound: bool) -> None`

## Functions

### `get_conversation_ids(uid: str) -> List[str]`

Return all conversation document IDs for a user without decrypting any fields.
IDs-only projection (``select([])``) — used for bulk operations like account deletion where
only the IDs are needed (e.g. to purge derived Pinecone vectors).

### `decode_manual_speaker_assignments(uid: str, raw: Any, compressed: bool) -> dict`

### `guard_match_score_size(data: dict, existing: Optional[dict] = None, path: Optional[str] = None) -> None`

Optional scores cannot push the existing document towards Firestore's ceiling.
Uses only the snapshot already read by the write owner. The 124 KiB
headroom matches sync's existing budget and covers unknown SDK types.

### `update_owner_recognition_diagnostics(uid: str, conversation_id: str, diagnostics: dict, *, firestore_client = None)`

Metadata-only terminal flush, including generations that never produced an identity map.

### `encode_conversation_for_write(uid: str, conversation_data: Dict[str, Any], level: str = 'standard', *, conversation_state: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]`

Encode a conversation exactly as the write path stores it.

The seam exists for harnesses that seed Firestore directly: a hand-written
document with a plain ``transcript_segments`` list is a state production
never writes, and seeding one hides encoding-aware guard bugs.

### `decode_transcript_segments_verified(uid: str, raw_segments: Any, compressed: bool) -> List[Any]`

Strict decode for callers outside this module: raises unless the blob decodes and decrypts.

### `raw_conversation_has_content(uid: str, conversation: Dict[str, Any], *, log_decode_failure: bool = True) -> bool`

Decide whether an un-decoded Firestore snapshot holds user content.

``transcript_segments`` is written compressed (and encrypted for enhanced
users), so an empty segment list is a non-empty blob on the raw document.
Only the decoded value distinguishes an empty recording from a real one.
Undecodable segments count as content: never delete data we cannot read.

### `effective_user_title(user_title: Any) -> Optional[str]`

The user's title override, or ``None`` when there is none.

A blank string is no override: applying it would erase the generated (or
deterministic) title and render the row "Untitled". Readers and the
processing persists that re-apply the override resolve ``user_title``
through this one rule, so the stored ``structured.title`` shows. The
user-facing title writes (PATCH, ``set_title``) are unchanged.

### `decode_open_loop_extractions(uid: str, raw: Any, compressed: bool) -> Optional[dict]`

Strict write-side round trip; unreadable retained content must abort the write.

### `get_open_loop_extractions(uid: str, conversation_data: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]`

Decode the server-only open-loop extractions from one raw conversation document.

Server-only by construction: the field is outside the Conversation wire
model, and this helper (not ``prepare_conversation_for_read``) is the only
intended reader. An absent, cleared, or undecodable value is None; a later
daily pass treats that as "no extractions", never as an error.

### `prepare_conversation_for_read(conversation_data: Optional[Dict[str, Any]], uid: str, *, firestore_client: Any = None, read_budget: Optional[ListReadBudget] = None) -> Optional[Dict[str, Any]]`

### `document_data_with_revision(document) -> Optional[Dict[str, Any]]`

Return Firestore document data with its canonical server revision.

### `prepare_photo_for_write(data: Dict[str, Any], uid: str, level: str) -> Dict[str, Any]`

### `prepare_photo_for_read(photo_data: Optional[Dict[str, Any]], uid: str) -> Optional[Dict[str, Any]]`

### `get_conversation_photos(uid: str, conversation_id: str, *, firestore_client: Any = None)`

`@prepare_for_read(decrypt_func=prepare_photo_for_read)`

### `iter_all_conversation_photos(uid: str)`

### `sync_conversation_search_index_public(uid: str, conversation_id: str) -> None`

Public alias for the post-write Typesense projection convergence.

### `is_soft_deleted(conversation: Optional[Mapping[str, Any]]) -> bool`

Whether a conversation is a soft-deleted tombstone.

A tombstone is invisible to the user, so any content operation that reads it
and writes derived state — merging its segments, or reprocessing to
regenerate structured data, action items, memories and embeddings —
resurrects data the user deleted. Such operations must reject a tombstone.

Shared predicate behind that contract (sync #10119 via `eligible_merge_target`,
merge #10262, reprocess, list/count/search after #15193 donor redirects).
Deliberately distinct from `discarded`, which stays revivable: the merge and
reprocess paths intentionally revive a discarded row. Redirect tombstones
also stamp `discarded=True` so the indexed `discarded == False` filter hides
them; `include_discarded=True` readers still consult this predicate.

### `is_visible_conversation(conversation: Optional[Mapping[str, Any]], *, include_discarded: bool = False, presentation: bool = False, include_recordings: bool = False, hide_home: bool = False, capture_only: bool = False, show_held: bool = False) -> bool`

`@phase_shadow.compare('home_visibility')`

Whether a stored conversation may be put in front of a user or downstream job.

### `upsert_conversation_with_lifecycle(uid: str, conversation_data: dict)`

`@set_data_protection_level(data_arg_name='conversation_data')` `@prepare_for_write(data_arg_name='conversation_data', prepare_func=partial(_prepare_conversation_for_write, allow_offload=False))` `@after_write('conversations')`

### `persist_processing_result_with_lifecycle(uid: str, conversation_data: dict, *, on_first_completion: Callable[[], None] | None = None, smart_merge_refresh: tuple[int, str] | None = None, expected_capture_group: tuple[str, int] | None = None, capture_group_notes_refresh: tuple[str, str] | None = None) -> bool`

`@set_data_protection_level(data_arg_name='conversation_data')` `@prepare_for_write(data_arg_name='conversation_data', prepare_func=partial(_prepare_conversation_for_write, allow_offload=False), preserve_result=True)` `@after_write('conversations')`

Merge a processor result into its conversation.

Deletion and stale sync transcript revisions are refused. With terminal-family
serving, content merges without regressing completed status or superseding
failure state. Only explicit user-restore authority permits failure to become
success. Flag off retains the legacy lifecycle merge.

``on_first_completion`` runs after a successful commit that transitioned the
existing row onto ``completed``. It must not raise; the persist outcome is
independent of observers.

### `create_conversation_if_absent_with_lifecycle(uid: str, conversation_data: dict) -> bool`

`@set_data_protection_level(data_arg_name='conversation_data')` `@prepare_for_write(data_arg_name='conversation_data', prepare_func=partial(_prepare_conversation_for_write, allow_offload=False), preserve_result=True)` `@after_write('conversations')`

Atomically create a conversation document if it does not already exist.

### `get_conversation(uid, conversation_id, *, firestore_client: Any = None, read_site: FirestoreReadSite = FirestoreReadSite.UNATTRIBUTED, include_transcript_decode_status: bool = False)`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)` `@with_photos(get_conversation_photos)`

### `get_conversation_raw_snapshot(uid: str, conversation_id: str, *, firestore_client: Any = None, field_paths: Optional[List[str]] = None, timeout: float | None = None) -> Optional[Dict[str, Any]]`

Return the stored conversation document with no read-path decoding.

Self-heal recovery verification compares the byte length of the stored
(compressed/encrypted) transcript field against the length recorded at
admission. The decoded ``get_conversation`` path would decompress it and
make every correct recovery look like content drift, so this read is the
raw ``to_dict()`` snapshot only.

### `resolve_sync_conversation_redirect(uid: str, conversation_id: str, *, firestore_client: Any = None, max_hops: int = 16) -> Optional[str]`

Resolve an owner bridge; user deletion remains terminal at every hop.

### `get_sync_redirected_conversation(uid: str, conversation_id: str, *, firestore_client: Any = None, read_site: FirestoreReadSite = FirestoreReadSite.UNATTRIBUTED) -> Optional[dict]`

`@read_origin('job:sync_operation_snapshot')`

Hydrate one checked snapshot; mutations still reread/CAS independently.

### `get_manual_speaker_receipt(uid: str, conversation_id: str, *, firestore_client: Any = None) -> dict`

The conversation's manual speaker receipt alone, without reading its transcript.

### `discover_public_conversation_owner(conversation_id: str, cached_uid: str = '') -> str`

Resolve a public owner from Firestore; cached hints never authorize access.

IDs are not globally unique. Discovery accepts exactly one stored-id match,
including private/deleted matches in the ambiguity check, and validates the
actual users/{uid}/conversations/{id} path before trusting owner_uid.

### `get_public_shared_conversation_bounded(uid: str, conversation_id: str, *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

Read only public-chat fields and decode the transcript within fixed bounds.

### `get_conversation_audio_stamp(uid: str, conversation_id: str) -> Optional[dict]`

Field-masked read of just the conversation_audio stamp — cheap enough for
the pusher's per-batch staleness check (the full doc carries transcripts).

### `get_conversations(uid: str, limit: int = 100, offset: int = 0, include_discarded: bool = False, statuses: List[str] = [], start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, categories: Optional[List[str]] = None, folder_id: Optional[str] = None, starred: Optional[bool] = None, date_field: str = 'created_at', *, metadata_only: bool = False, presentation: bool = False, cursor: Optional[str] = None, page_envelope: bool = False, cursor_page: Optional[Dict[str, Any]] = None)`

`@_with_conversation_cursor_envelope` `@prepare_for_read(decrypt_func=prepare_conversation_for_read)` `@with_photos(get_conversation_photos)`

### `get_conversations_count(uid: str, include_discarded: bool = False, statuses: Optional[List[str]] = None, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, categories: Optional[List[str]] = None, folder_id: Optional[str] = None, starred: Optional[bool] = None, sources: Optional[List[str]] = None, hide_home: bool = False, include_recordings: bool = False)`

### `count_conversations_with_geolocation(uid: str, *, firestore_client: Any = None) -> int`

Approximate count of the user's conversations that carry a geolocation.

Single-field ``geolocation.latitude != null`` aggregation, served by
Firestore's automatic single-field index. Adding ``discarded == False``
would combine an inequality with an equality and need a composite index
that is not declared, so discarded conversations (including redirect
tombstones, which are stamped ``discarded=True``) are included in this count.

### `get_conversations_without_photos(uid: str, limit: int = 100, offset: int = 0, include_discarded: bool = False, statuses: List[str] = [], sources: Optional[List[str]] = None, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, categories: Optional[List[str]] = None, folder_id: Optional[str] = None, starred: Optional[bool] = None, budget: Optional[ListReadBudget] = None, list_fields_only: bool = False, *, presentation: bool = False, include_recordings: bool = False, hide_home: bool = False, capture_only: bool = False, show_held: bool = False, cursor: Optional[str] = None, page_envelope: bool = False, cursor_page: Optional[Dict[str, Any]] = None)`

`@_with_conversation_cursor_envelope` `@prepare_for_read(decrypt_func=prepare_conversation_for_read)`

Same as get_conversations but without loading photos.
Much faster for list endpoints and bulk operations where full photo base64 isn't needed.

With a request ``budget`` (#11831) the server-side ``offset()`` is charged
before the query — Firestore bills and streams every skipped row, so a
large offset consumes real read work — and the page's stream runs under
the budget's per-RPC timeout with each fetched row charged. An offset
that exhausts the allowance returns an empty, explicitly truncated page
instead of pretending to be complete.

### `get_mcp_conversations_by_id(uid: str, conversation_ids: List[str], *, include_transcript: bool, include_discarded: bool = False, firestore_client: Any = None, extra_field_paths: Optional[List[str]] = None) -> List[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)`

Return MCP card fields, optionally with transcript blobs, without photos or other result payloads.

### `iter_all_conversations(uid: str, batch_size: int = 400, include_discarded: bool = True, *, include_recordings: bool = False)`

Yield all conversations for a user, decrypted, in batches. Used for streaming data export.

### `mark_playback_deferred(uid: str, conversation_id: str, epoch: str) -> bool`

Write opaque rollback metadata without reading or recreating the owner.

### `audio_files_revision(files: list[dict]) -> list[tuple]`

### `update_conversation(uid: str, conversation_id: str, update_data: dict, *, record_owner_out: dict | None = None, expected_audio_files: list[dict] | None = None) -> bool`

`@after_write('conversations')`

Apply ``update_data`` to a conversation.

Returns False when the conversation no longer exists, so callers that keep
producing work for it (e.g. the pusher's private-cloud audio sync) can stop
instead of writing into a deleted owner.

### `claim_record_lane_owner(uid: str, conversation_id: str, owner: str, expected_updated_at, *, firestore_client = None)`

CAS against the caller's loaded revision: one owner, zero added reads.

### `refresh_conversation_after_chat_edit(uid: str, conversation_id: str) -> None`

Reconcile derived conversation views after an edit or inverse commits.

### `record_demand_enrichment_checkpoint(uid: str, conversation_id: str, digest: str, *, firestore_client: Any = None) -> bool`

Blind metadata-only checkpoint. Never recreate a removed conversation.

### `update_conversation_chat(uid: str, conversation_id: str, expected: dict, update_data: dict) -> dict`

Apply a confirmed correction without touching transcript or lifecycle fields.

### `try_claim_conversation_memory_analytics(uid: str, conversation_id: str, firestore_client: Any = None) -> bool`

Atomically claim the one analytics success slot for a conversation.

The marker lives in Firestore under the authoritative conversation document,
rather than in a best-effort cache. ``create`` is atomic: the caller that
creates the marker is the only caller allowed to capture the optional
analytics event; an existing marker means a retry/re-finalization must not
emit again. It deliberately has no TTL, so Redis loss, cache eviction, and
arbitrary retry windows cannot re-open the slot.

Callers must treat storage errors as *not acquired*. This is telemetry-only:
failing closed avoids a possible duplicate and must never interrupt the
underlying conversation extraction.

### `create_audio_files_from_chunks(uid: str, conversation_id: str, *, listed_chunks: Optional[List[dict]] = None) -> List[AudioFile]`

Create audio file records by merging chunks from a conversation.
Chunks are merged unless there's a gap > 30 seconds between segments.

Args:
    uid: User ID
    conversation_id: Conversation ID

Returns:
    List of AudioFile objects

### `update_conversation_title(uid: str, conversation_id: str, title: str)`

`@after_write('conversations')`

### `update_conversation_summary(uid: str, conversation_id: str, app_id: Optional[str], content: str) -> str`

`@after_write('conversations')`

Update the conversation's displayed summary.

If app_id is None: writes to structured.overview (default backend overview)
and removes the structured sections projection.  Sections are a structured
representation of the generated overview; once a user edits the overview,
retaining them would expose stale evidence or let a client compose the old
note after the new text.
If app_id is set: rewrites the matching apps_results entry's content.

The read and write are one transaction so the edit cannot be based on a
stale app-result array, and both paths advance ``updated_at`` together with
the content mutation.

Returns:
    'ok' on success, 'not_found' if conversation missing,
    'app_result_not_found' if app_id given but no matching apps_results entry,
    'app_result_ambiguous' if multiple entries share that app_id.

### `update_conversation_segment_text(uid: str, conversation_id: str, segment_id: str, text: str, *, firestore_client: Any = None) -> str`

`@after_write('conversations')`

Correct a captured segment through an encrypted, journaled projection.

### `delete_conversation_photos(uid: str, conversation_id: str) -> int`

Delete all photos in a conversation's photos subcollection.

IMPORTANT: Firestore does NOT cascade delete subcollections when you delete
a parent document. This function must be called before deleting a conversation.

Args:
    uid: User ID
    conversation_id: Conversation ID

Returns:
    Number of photos deleted

### `delete_pipeline_ledger_row(uid: str, conversation_id: str) -> None`

Remove the capture's sibling ledger row; a deleted capture must not leave one.

The ledger is a sibling collection, not a child of the conversation, so the
recursive child sweep in :func:`delete_conversation` never reaches it. A
failure is raised, not swallowed: a deletion that reports success must not
leave the user-owned row behind until its TTL. The delete is idempotent, so
the caller's retry completes it.

### `delete_conversation(uid, conversation_id)`

Delete a conversation and every subcollection underneath it.

Firestore does not cascade, and a conversation owns more than ``photos``: the per-provider
post-processing transcripts (verbatim segment text), the Hume emotion predictions, and the
analytics marker. Purging only photos left those behind as data no query can reach — not even
the account-deletion wipe, which walks *existing* documents and never sees a deleted parent.
Children are enumerated live, so a subcollection added later is purged too.

### `get_conversations_by_id(uid, conversation_ids, include_discarded: bool = False, *, read_site: FirestoreReadSite = FirestoreReadSite.UNATTRIBUTED, include_recordings: bool = False)`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)` `@with_photos(get_conversation_photos)`

### `get_conversations_by_id_without_photos(uid, conversation_ids, include_discarded: bool = False, *, read_site: FirestoreReadSite = FirestoreReadSite.UNATTRIBUTED, include_recordings: bool = False, read_budget: Optional[ListReadBudget] = None)`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read, read_budget_arg='read_budget')`

### `get_conversations_to_migrate(uid: str, target_level: str) -> List[dict]`

Finds all conversations that are not at the target protection level by fetching all documents
and filtering them in memory. This simplifies the code but may be less performant for
users with a very large number of documents.

### `migrate_conversations_level_batch(uid: str, conversation_ids: List[str], target_level: str)`

Migrates each conversation atomically; photos retain their batched migration path.

### `get_in_progress_conversation(uid: str)`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)` `@with_photos(get_conversation_photos)`

### `get_processing_conversations(uid: str)`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)` `@with_photos(get_conversation_photos)`

### `get_conversations_finished_after(uid: str, *, status: str, finished_after: datetime, limit: int = 25, include_hidden: bool = False, firestore_client = None) -> List[Dict[str, Any]]`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)`

Conversations in ``status`` whose last activity is at or after ``finished_after``.

Duplicate-capture detection (#3244) asks for the captures that were still
running when this recording started; ordering by the activity clock keeps
the bounded page on the rows nearest that start. Later rows may also
overlap; the caller reports saturation. Photos are not loaded.

### `get_conversation_for_capture_check(uid: str, conversation_id: str, *, firestore_client = None)`

Decrypted conversation plus the fingerprint of the stored transcript, from one snapshot.

Capture grouping confirms shared speech on the decrypted text, then fences
its transaction on the fingerprint so a transcript that changed in between
cannot be grouped on stale evidence. Returns ``(None, None)`` when absent.

### `link_duplicate_capture(uid: str, primary: Any, secondary: Any, overlap: dict, *, firestore_client = None) -> bool`

Add a hint only while both completed capture snapshots still match.

Read both documents before writing; deletion, discard, or capture-window
changes after discovery fence the link. Never alter lifecycle or content.

### `transition_conversation_status(uid: str, conversation_id: str, status: str)`

### `claim_conversation_status_in_txn(current: Mapping[str, Any], *, expected_status: str | None, claimed_status: str, extra_updates: Mapping[str, Any] | None = None, expected_fields: Mapping[str, Any] | None = None, allow_discarded: bool = False, terminal_family: str | None = None, terminal_family_at: datetime | None = None) -> dict | None`

Pure claim decision for a snapshot read by the caller's transaction.

No reads, writes, metrics or hooks. The caller binds client projections to
this snapshot before passing extra_updates, restores any quiet-check debt,
then writes the returned patch. None is CAS refusal. A supplied timestamp
keeps clock reads outside the core as well.

### `claim_conversation_status(uid: str, conversation_id: str, expected_status: ConversationStatus, claimed_status: ConversationStatus, extra_updates: Optional[Dict[str, Any]] = None, *, expected_fields: Optional[Dict[str, Any]] = None, allow_discarded: bool = False) -> bool`

CAS the status and optional privacy/job-generation guards.

Projection updates bind to this transaction's stored transcript. A stale
hash-bound projection is dropped without failing the status claim.

### `set_conversation_as_discarded(uid: str, conversation_id: str)`

### `rule_discard_outcome(uid: str, conversation_id: str, relevance_decision: dict, *, expected_sync_content_revision: Optional[int] = None) -> str`

Hide a row the relevance rules settled after the fact (backfill).

Transactional so it never overrides what happened since the scan: a
deleted, user-restored or revised row is ``refused``. A row that is already
stored hidden is ``already_discarded``: that state is what the caller wanted,
but nothing changed, so no cache or index side effect runs. Only a write
returns ``discarded``. A pending or Go-owned row returns
``finalization_owned_elsewhere``.

### `discard_by_relevance(uid: str, conversation_id: str, relevance_decision: dict, *, expected_sync_content_revision: Optional[int] = None) -> bool`

True only when this call hid the row; see ``rule_discard_outcome``.

### `restore_conversation_from_discarded(uid: str, conversation_id: str, *, return_snapshot: Literal[True]) -> Optional[dict]`

`@overload`

### `restore_conversation_from_discarded(uid: str, conversation_id: str, *, return_snapshot: Literal[False] = ...) -> bool`

`@overload`

### `restore_conversation_from_discarded(uid: str, conversation_id: str, *, return_snapshot: bool = False)`

### `has_created_calendar_events(structured: object) -> bool`

Historical calendar confirmations can predate the owner revision marker.

### `update_conversation_events(uid: str, conversation_id: str, events: List[dict])`

### `update_conversation_action_items(uid: str, conversation_id: str, action_items: List[dict])`

### `get_action_items(uid: str, limit: int = 100, offset: int = 0, include_completed: bool = True, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None)`

Fetch action items directly from conversations collection

### `update_conversation_finished_at(uid: str, conversation_id: str, finished_at: datetime)`

### `clear_client_processing(payload: Dict[str, Any]) -> None`

Stamp an explicit projection clear onto an already-prepared write.

Distinct from omitting the key (generic persist: leave a stored projection)
and from writing ``None`` (stripped so a merge cannot clobber a newer write).
A transcript-text or attribution mutation is the genuine-clear path: the
stored projection described a transcript that no longer exists. Applied
after ``_prepare_conversation_for_write`` so the Firestore sentinel is not
copied through that helper. ``DELETE_FIELD`` on an absent key is a no-op.

### `summary_source_reference_invalidations(structured: Any, segment_id: str) -> Dict[str, Any]`

Return structured fields whose evidence includes an edited segment.

Structured summaries remain user-visible after a transcript edit, so this
deliberately preserves every item's content and metadata. Clearing the
complete reference list for an affected item avoids presenting a partial
set of IDs as authoritative for text that has changed. The returned paths
are suitable for merging into the same Firestore transaction payload.

### `extra_updates_with_bound_client_processing(uid: str, current: Mapping[str, Any], extra_updates: Mapping[str, Any] | None, *, transcript_corrections: list[dict] | None = None) -> BoundExtraUpdates`

Copy ``extra_updates``, dropping any projection that does not bind to ``current``.

The digest is over the stored transcript as this transaction sees it.
Decode is strict: the permissive read decoder maps an undecryptable blob
to ``[]``, whose digest is a public constant any client can send. Binding
is not a read path — if the snapshot cannot be decoded, the projection is
dropped and every other field is left for the caller to commit. A
successfully decoded empty list still binds to the empty-transcript
digest. Non-canonical stored identity (``transcript_sha256_for_binding``
is None) and digest mismatch also drop the projection. A drop is never a
request error; the conversation still finalizes.

Returns a dict whose ``submitted_projection_bound`` attribute is True only
when a submitted projection field survived. If ``extra_updates`` carries
``CLIENT_PROCESSING_BIND_REPORT_KEY``, that nested report is filled with
the same answer and the key is omitted from the write payload.

### `bind_client_processing(uid: str, conversation_id: str, mutation: Mapping[str, Any], *, firestore_client: Any = None) -> bool`

Write a projection iff it binds to the stored transcript in this transaction.

``mutation`` is the ingress payload from ``client_processing_mutation``.
The digest comparison uses the transactional snapshot, not a route-level
read. Mismatch, non-canonical stored identity, or a missing row: return
False without writing. Never raises for a lost race.

### `assign_conversation_speaker(uid: str, conversation_id: str, *, person_id = None, is_user = False, segment_ids = None, speaker_id = None, segment_index = None, use_for_speech_training = True, evidence_source = SOURCE_MANUAL, firestore_client = None, rejection = None, owner_segment_ids = None, time_range = None, segment_only = False, owner_confirmation = None, expected_voices = None, decided_at = None, recording_voice_defaults = False)`

Commit the manual edit, provenance, label evidence and invalidation in one transaction.

### `update_conversation_segments(uid: str, conversation_id: str, segments: List[dict], finished_at: datetime = None, data_protection_level: str = None, *, started_at: datetime = None, audio_timeline: Optional[dict] = None, capture_evidence: Optional[dict] = None, firestore_client: Any = None, invalidate_client_processing: bool = True, return_segments: bool = False, preserve_unseen: bool = False, live_segments: Optional[List[dict]] = None, live_capture_reasons: Optional[Dict[str, str]] = None, live_capture_proofs: Optional[Dict[str, CaptureWindowProof]] = None, segment_update_fields: Optional[tuple[str, ...]] = None, owner_recognition_diagnostics: Optional[dict] = None)`

Merge live speech transactionally against the current receipt and pinned timeline.

Field-only writes preserve stored text/spans. Live writes return the durable
merge and clear any hash-bound client projection that the new transcript
invalidates. ``invalidate_client_processing=False`` avoids a redundant clear
only when no projection is stored. The first audio-timeline marker and its
origin pin atomically; later callers cannot move that origin.

### `translation_materialization_is_current(uid: str, conversation: Dict[str, Any], segment: Dict[str, Any], target: str, policy_version: str, source_hint: str = '') -> bool`

Treat missing or mismatched private provenance as a cache miss.

### `materialize_translation(uid: str, conversation_id: str, segment_id: str, source_text: str, target: str, translated_text: str, *, source_hint: str = '', policy_version: str = 'legacy', admission_kind: str = 'live', reservation: TranslationReservation | None = None, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

Fence a display translation against the current source and merge one target.

### `reserve_share_email_recipients(uid: str, conversation_id: str, emails: list[str], *, now_epoch: float | None = None) -> tuple[list[str], list[str], list[str]]`

Atomically decide who this request owns dispatching.

Returns ``(to_dispatch, already_sent, in_flight_elsewhere)``.

Two ledgers, deliberately distinct. ``share_email_sent_to`` means an email
definitively went out; ``share_email_in_flight`` means some request is
dispatching right now. Collapsing them lets a concurrent duplicate report
success for a send that is still in flight — and if that send then fails and
releases its claim, nobody sent anything while somebody was told otherwise.
A caller that finds a live claim it does not own is told so, not lied to.

### `confirm_share_email_recipients(uid: str, conversation_id: str, emails: list[str]) -> None`

Record a definitive send and drop its in-flight claim, in that order.

### `release_share_email_recipients(uid: str, conversation_id: str, emails: list[str]) -> None`

Drop claims after a definitive failure so a retry can dispatch again.

Only the in-flight claim is dropped; nothing is removed from the sent
ledger, because a recipient only lands there once delivery was definitive.

### `set_conversation_visibility(uid: str, conversation_id: str, visibility: str)`

### `publish_conversation_visibility_if_private(uid: str, conversation_id: str)`

Atomically flip visibility private→shared, preserving concurrent shares.

The write carries a last_update_time precondition from the same read that
observed 'private', so a concurrent writer (including one setting 'public')
voids this publish instead of being downgraded. Returns
``(published, update_time)`` where ``update_time`` is the publish write's
own WriteResult timestamp — the CAS token for rollback. ``(False, None)``
means the conversation was (or became) link-visible some other way and this
request must neither re-publish nor roll back.

### `set_conversation_visibility_if_unchanged(uid: str, conversation_id: str, visibility: str, last_update_time) -> bool`

Write visibility only if the doc is untouched since ``last_update_time``.

Firestore's native precondition makes this an ownership check: any
concurrent write — even one that stored the same visibility value — bumps
update_time and fails the precondition, so a rollback can never clobber
another actor's share. Returns False when skipped.

### `set_conversation_starred(uid: str, conversation_id: str, starred: bool)`

### `unlock_all_conversations(uid: str, *, limit: Optional[int] = None) -> int`

Unlock all locked rows, or one bounded page when limit is supplied.

### `set_postprocessing_status(uid: str, conversation_id: str, status: PostProcessingStatus, fail_reason: str = None, model: PostProcessingModel = PostProcessingModel.prerecorded)`

### `store_model_segments_result(uid: str, conversation_id: str, model_name: str, segments: List[TranscriptSegment])`

### `store_model_emotion_predictions_result(uid: str, conversation_id: str, model_name: str, predictions: List[hume.HumeJobModelPredictionResponseModel])`

### `get_conversation_transcripts_by_model(uid: str, conversation_id: str)`

### `store_conversation_photos(uid: str, conversation_id: str, photos: List[ConversationPhoto], *, firestore_client: Any = None) -> bool`

### `assign_sync_conversation(uid: str, incoming: dict, *, candidate_id = None, target_id = None, firestore_client = None, before_assign: Callable[[Any], None] | None = None, validate_plan: Callable[[Any, dict], None] | None = None, after_assign: Callable[[Any, tuple], None] | None = None, retry_contention: bool = False, timing: bool = False, defer_index: Callable[[str, str, list[str]], None] | None = None, absorb_contained_processed_donor: bool = False)`

`@set_data_protection_level(data_arg_name='incoming')`

Atomically choose, create or append a sync conversation; ``timing`` logs bounded sub-phases.

``defer_index`` takes the post-commit search/people-stats step off this
call: it receives the canonical and its donor lineage, and the caller
converges each conversation once later (``index_sync_assignment``).

### `index_sync_assignment(uid: str, conversation_ids, donor_ids) -> None`

Fail-open search and people-stats convergence after sync assignment commits.

Donors are redirect tombstones and are deleted directly. Every other id is
converged from its current durable state, so a late or coalesced call
cannot index stale content or resurrect a donor.

### `eligible_merge_target(conversation: Optional[dict]) -> bool`

Whether synced audio may merge into this conversation (#10033).

A soft-deleted tombstone must never absorb new segments: the user cannot
see it, so merged audio disappears — recordings that "never create a
conversation". Discarded rows stay eligible; the merge path reprocesses
and revives them.

### `select_closest_conversation(conversations, start_timestamp: int, end_timestamp: int) -> Optional[dict]`

Pure closest-by-boundary choice among eligible merge targets (#10033).

### `get_closest_conversation_to_timestamps(uid: str, start_timestamp: int, end_timestamp: int, *, window_seconds: int = 120, eligible: Optional[Callable[[dict], bool]] = None) -> Optional[dict]`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)` `@with_photos(get_conversation_photos)`

### `get_last_completed_conversation(uid: str) -> Optional[dict]`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)` `@with_photos(get_conversation_photos)`

### `promote_final_pass_if_current(uid, conversation_id, segments, *, expected_updated_at, clock_offset, firestore_client = None)`

Revision-fenced speaker-only promotion preserving the stored transcript.

### `complete_sync_processing_hold(uid: str, conversation_id: str, expected_revision: int | None, snapshot: dict | None, *, automatic: bool = True, firestore_client: Any = None) -> bool`

Finish a hold epoch only after processing and its existing effects succeeded.

A failure before this receipt leaves normal worker retries owed. A newer
append wins; completing an older run cannot clear its quiet/max-hold clock.

## Internal functions

### `_decrypt_conversation_data(conversation_data: Dict[str, Any], uid: str, *, firestore_client = None) -> Optional[Dict[str, Any]]`

### `_protect_json_value(value: Any, uid: str, level: str) -> Any`

### `_reveal_json_value(raw: Any, uid: str, compressed: bool) -> Any`

### `_reveal_manual_speaker_assignments_for_read(data: Dict[str, Any], uid: str) -> None`

### `_reveal_match_scores_for_read(data: Dict[str, Any], uid: str) -> None`

### `_drop_match_scores(data: dict, reason: str = 'other') -> None`

### `_merge_owner_diagnostics(payload: dict, current: dict, path = None) -> None`

Optional plaintext metadata; existing content commits must win every size/fault race.

### `_prepare_conversation_for_write(data: Dict[str, Any], uid: str, level: str, *, preserve_transcript_identity: bool = False, conversation_id: Optional[str] = None, conversation_state: Optional[Mapping[str, Any]] = None, allow_offload: bool = True) -> Dict[str, Any]`

### `_offload_processing_transcript(uid: str, data: dict, current: Optional[Mapping[str, Any]] = None) -> None`

Called after lifecycle/privacy guards; replay uploads outside the txn.

### `_decode_transcript_segments_strict(uid: str, raw_segments: Any, compressed: bool, *, require_decryption: bool = False) -> List[Any]`

### `_decode_public_transcript_segments_bounded(uid: str, raw_segments: Any, *, compressed: bool, max_stored_bytes: int = _PUBLIC_TRANSCRIPT_MAX_STORED_BYTES, max_decoded_bytes: int = _PUBLIC_TRANSCRIPT_MAX_DECODED_BYTES, max_segments: int = _PUBLIC_TRANSCRIPT_MAX_SEGMENTS, max_segment_text_chars: int = _PUBLIC_TRANSCRIPT_MAX_SEGMENT_TEXT_CHARS, decompressor_factory: Callable[[], Any] = zlib.decompressobj, retain_anchors: bool = False) -> List[Dict[str, Any]]`

Decode only the bounded compressed transcript shape used by public chat.

### `_reveal_user_corrections_for_read(data: Dict[str, Any], uid: str) -> None`

### `_sync_conversation_search_index(uid: str, conversation_id: str) -> None`

Converge the Typesense projection after a durable write (fail-open).

The import stays inside the hook on purpose: several test harnesses load
this module against stubbed ``utils`` packages without a real
``utils.conversations`` path, and a module-top import of the projection
breaks them (PR #12819 round one).

### `_delete_conversation_search_index(uid: str, conversation_id: str) -> None`

Remove one conversation from Typesense after a durable delete (fail-open).

### `_reapply_current_manual_assignments(uid: str, write_data: dict, existing: dict) -> None`

A processor owns content, never the receipt read in its commit transaction.

### `_batch_identity_membership_current(uid, incoming, existing)`

### `_stage_notes_identity(transaction, user_ref, write_data, existing)`

### `_conversation_list_cursor_enabled(uid: Optional[str]) -> bool`

### `_with_conversation_cursor_envelope(func)`

### `_visibility(**options)`

### `_collect_cursor_conversation_page(conversations_ref, *, limit, include_discarded, budget, bookmark, presentation = False, include_recordings = False, hide_home = False, capture_only = False, show_held = False, report = None)`

Bound the scan by page size plus the hidden-row allowance.

``report`` (when given) receives ``storage_rows`` and ``has_more``.

### `_collect_visible_conversation_page(conversations_ref: Any, *, limit: int, offset: int, include_discarded: bool, budget: Optional[ListReadBudget] = None, uid: Optional[str] = None, cursor: Optional[str] = None, cursor_page: Optional[Dict[str, Any]] = None, cursor_filters: Optional[Dict[str, Any]] = None, sort_field: str = 'created_at', presentation: bool = False, include_recordings: bool = False, hide_home: bool = False, capture_only: bool = False, show_held: bool = False) -> List[Dict[str, Any]]`

Page visible rows.

``include_discarded=True`` scans and fills, because donor tombstones are not
excluded by an indexed flag; its ``offset`` counts visible rows.
``include_discarded=False`` keeps the indexed ``discarded == False`` query's
server ``limit``/``offset`` (desktop parity), so its ``offset`` counts
storage rows. If that window is full but some rows are hidden, keep reading
after the last snapshot until the page is full or the hidden-row cap hits.

``cursor_page`` (when given) receives ``storage_rows``, the amount the
caller's next ``offset`` must advance by, and ``has_more``, whether the scan
stopped before the end of the query. A short page is not the end: a long
hidden run can cut a page short while more visible rows remain behind it.
With the cursor lever on it also receives ``next_cursor``.

### `_drop_summary_memo(uid: str) -> None`

Forget a request-scoped summary read after its transaction commits.

Importing the memo cache registers Prometheus series. Conversation imports
stay free of that until a summary write has actually committed.

### `_quality_processing_notes(uid: str, data: dict, existing: Mapping[str, Any]) -> None`

### `_hydrate_sync_conversation_snapshot(uid: str, conversation_data: dict, *, firestore_client: Any = None, read_site: FirestoreReadSite = FirestoreReadSite.UNATTRIBUTED) -> Optional[dict]`

`@prepare_for_read(decrypt_func=prepare_conversation_for_read)` `@with_photos(get_conversation_photos)`

### `_get_conversations_by_id(uid, conversation_ids, include_discarded: bool = False, *, read_site: FirestoreReadSite = FirestoreReadSite.UNATTRIBUTED, include_recordings: bool = False, read_budget: Optional[ListReadBudget] = None)`

### `_record_terminal_claim_refusal(family: str, reason: str) -> None`

### `_terminal_family_serving(uid: str) -> bool`

### `_conversation_claim_matches(current, expected_status, expected_fields = None, *, allow_discarded = False)`

### `_processing_result_update_fields(data: Mapping[str, Any]) -> dict`

Preserve set(merge=True)'s recursive leaf mask in one update of an existing row.

Empty maps replace that map; arrays and scalars are leaves. FieldPath quotes
literal dotted/backtick keys rather than treating them as update paths.

### `_page_eligible_action_item_count(conversation: dict, include_completed: bool) -> int`

How many of a conversation's action items the flattening below would keep.

### `_projection_digest(candidate: Any) -> Any`

### `_log_unbound_projection(reason: str, candidate: Any) -> None`

Content-free reject. Provenance is never logged here; the route already
warned on the pre-check. A lost race (T1 verified, T2 stored) is not a
request error — the conversation still finalizes without the projection.

### `_is_unbound_projection_field_path(key: str) -> bool`

True when ``key`` writes under a projection root by any spelling but its plain name.

Firestore parses an update key as a field path, so a projection is not
only reachable as the exact name ``client_processing``. ``a.b`` is a
nested write, and a backtick-quoted segment is the same field spelled
differently: a quoted projection root, alone or followed by .structure.title,
resolves to the protected root while looking nothing like it to a string
comparison.
Parse with Firestore's own parser and accept only the plain exact name,
which is what the digest bind operates on.

A key Firestore itself cannot parse is left alone: it is not a path to
anything, and the write rejects it.

### `_stamp_bind_report(report: Any, bound: bool) -> None`

### `_in_flight_field(email: str) -> str`

Field path for one recipient's dispatch claim.

An address contains characters (dots, `@`) that Firestore's field-path
syntax reads as structure, so the segment is quoted by the client's own
FieldPath rather than by hand — escaping only the dots still left `@`
unparseable and failed the write.

### `_visibility_patch(uid: str, visibility: str) -> dict`
