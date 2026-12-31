# `utils.conversations.merge_conversations`

<small>`utils/conversations/merge_conversations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/merge_conversations.py)</small>

Conversation Merge Utilities (Simplified)

This module provides functions for merging multiple conversations into one.
1. Creates a NEW conversation with merged raw data
2. Calls process_conversation() to generate all derived data
3. Deletes ALL source conversations

**`_UTC_MIN`** = `datetime.min.replace(tzinfo=timezone.utc)`

**`_TIMESTAMP_FIELDS`** = `('started_at', 'finished_at', 'created_at')`

**`_COPY_RATE_LIMIT_ATTEMPTS`** = `4`

**`_COPY_RATE_LIMIT_BASE_SECONDS`** = `1.0`


## class `MergeFailurePhase(str, Enum)`

Where perform_merge_async had progressed when failure handling runs.

- **`BEFORE_SOURCE_DELETION`** = `'before_source_deletion'`
- **`SOURCE_DELETION_STARTED`** = `'source_deletion_started'`

## Functions

### `validate_merge_compatibility(conversations: List[Dict]) -> Tuple[bool, Optional[str], Optional[str]]`

Validate if conversations can be merged.

Args:
    conversations: List of conversation dictionaries

Returns:
    Tuple of (is_valid, error_message, warning_message)

Rejection criteria (hard failures):
- Less than 2 conversations
- Duplicate conversations
- Any conversation is a soft-deleted tombstone
- Any conversation is locked
- Any conversation is not completed (processing/merging/in_progress)

Warning criteria (soft, user informed but not blocked):
- Large time gaps between conversations (> 1 hour)

### `perform_merge_async(uid: str, conversation_ids: List[str], reprocess: bool = True, *, merge_job_id: str | None = None, merge_lease_epoch: int = 0, merge_target_id: str | None = None) -> bool | None`

Background task to perform conversation merge.

Simplified flow:
1. Fetch all source conversations
2. Merge raw data (transcripts, photos)
3. Copy audio chunks with adjusted timestamps
4. Create NEW conversation with merged raw data
5. Process conversation (generates title, summary, action items, memories, etc.)
6. Delete ALL source conversations
7. Send FCM notification

Args:
    uid: User ID
    conversation_ids: List of conversation IDs to merge
    reprocess: Whether to process merged conversation (generate summary, etc.)

### `retract_sync_bridge_source(uid: str, source_id: str) -> None`

Retract derived data, retaining redirect/audio; propagate failures for retry.

### `copy_sync_bridge_audio(uid: str, source_id: str, target_id: str) -> None`

Copy retained donor audio strictly; never checkpoint a failed copy.

### `delete_conversation_with_sync_sources(uid: str, conversation_id: str, *, merged_into: Optional[str] = None, conversation_row: Optional[Dict] = None) -> None`

User/source deletion owns retained bridge artifacts, unlike raw DB deletion.

### `cleanup_failed_merge_target(uid: str, merged_conversation_id: str) -> bool`

Retract merged-target memories and remove its artifacts.

Returns True when cleanup completed. Canonical retraction failure aborts
artifact deletion so live memories cannot be left dangling.

### `delete_merged_source(uid: str, conversation_id: str, target_id: str) -> None`

Replay the existing idempotent derived/source retraction for a sealed merge.

## Internal functions

### `_coerce_dt(value)`

### `_photo_created_at_sort_key(photo: Dict) -> datetime`

### `_normalize_conversation_timestamps(conversations: List[Dict]) -> List[Dict]`

Return shallow-copied conversation dicts with timestamp fields coerced.

Older conversation docs persisted ``started_at`` / ``finished_at`` /
``created_at`` as ISO strings while newer docs store them as Firestore
``Timestamp`` (deserialised to tz-aware ``datetime``). Mixed shapes break
``sorted()`` key comparisons, ``max()``, datetime subtraction in
``_merge_transcript_segments``, and ``.isoformat()`` calls in
``perform_merge_async`` — each of which would otherwise raise and trip
the outer ``except`` in ``perform_merge_async``, silently failing the
merge for the same user population fixed by ``_coerce_dt`` in the
validation step.

We shallow-copy each dict so the source row in the caller's list isn't
mutated. Unparseable timestamps degrade to ``None``; downstream sites
already guard against ``None`` (e.g. ``if prev_finished and curr_started``)
so a single bad field does not abort the merge.

### `_merge_transcript_segments(conversations: List[Dict]) -> List[Dict]`

The merged transcript of ``_merge_transcript_segments_with_placements``, without the placements.

### `_merge_transcript_segments_with_placements(conversations: List[Dict]) -> Tuple[List[Dict], List[List[int]]]`

Merge transcript segments from all conversations sequentially.

Strategy:
- Sort conversations by started_at
- Append segments sequentially
- Adjust timestamps to account for gaps between conversations
- Sort the merged segments by start, so overlapping sources interleave

Args:
    conversations: List of conversation dictionaries (already sorted by started_at)

Returns:
    The merged transcript segment dictionaries, and the placements:
    ``placements[k][i]`` is the merged index of segment ``i`` of ``conversations[k]``.
    The correction transfer needs them because an interleaved source is not one block.

### `_resolve_merged_finished_at(sorted_convs: List[Dict]) -> Optional[datetime]`

Return the latest real ``finished_at`` among sources, or None if none has one.

``max(c.get("finished_at") or _UTC_MIN for c in sorted_convs)`` used to leak
the ``_UTC_MIN`` (year 0001) sentinel straight into the merged conversation's
``finished_at`` field whenever every source had ``finished_at: None`` — the
sentinel exists to keep comparisons total, not to become persisted data.

### `_collect_all_photos(uid: str, conversations: List[Dict]) -> List[Dict]`

Fetch and merge photos from all conversation subcollections.

Strategy:
- Fetch photos from each conversation's subcollection
- Deduplicate by photo ID
- Sort by created_at

Args:
    uid: User ID
    conversations: List of conversation dictionaries

Returns:
    List of photo dictionaries

### `_copy_audio_chunks_for_merge(uid: str, conversations: List[Dict], new_conversation_id: str, *, strict: bool = False, skip_existing: bool = False) -> List[AudioFile]`

Copy audio chunks from all source conversations to new conversation.

Audio chunks are stored in GCS at:
    chunks/{uid}/{conversation_id}/{timestamp}.bin  (or .enc for encrypted)
    chunks/{uid}/{conversation_id}/{first_ts}-{last_ts}.batch.bin  (batch blobs)

The filenames contain absolute Unix timestamps (when chunk was recorded).
We preserve original filenames to maintain both single-chunk and batch blob naming.

Strategy:
- Copy all chunks from all conversations to new conversation path
- Preserve original filenames (handles single and batch blobs)
- Create AudioFile records from the copied chunks

Args:
    uid: User ID
    conversations: List of conversation dictionaries (sorted by started_at)
    new_conversation_id: ID for the new merged conversation
    skip_existing: Sync bridges re-run for every late append to a donor. Skip a
        destination that already holds the same bytes, and create/replace only under a
        generation precondition so concurrent bridges never mutate one object twice.

Returns:
    List of AudioFile objects

### `_copy_chunk_with_backoff(uid: str, bucket: Any, source_blob: Any, new_path: str, *, if_generation_match: Optional[int] = None, bridge: bool = False) -> None`

Copy one object, retrying only GCS 429 with bounded equal-jitter backoff.

### `_copied_source_identity(chunk: Dict) -> Dict`

Checksum and size of the object copy_blob actually reads.

The copy reads the listed object in the bucket it was listed from, so the
listing's own checksum describes exactly the copied bytes.

### `_same_object(blob: Any, identity: Dict) -> bool`

### `_copy_bridge_chunk(uid: str, bucket: Any, source_blob: Any, new_path: str, identity: Dict, current: Any) -> None`

Idempotent bridge copy: skip identical bytes, never overwrite a concurrent writer.

### `_determine_visibility(conversations: List[Dict]) -> str`

Determine visibility for merged conversation.

Strategy: Most restrictive wins (private > shared > public)

### `_shared_client_device_provenance(conversations: List[Dict]) -> Tuple[Optional[str], Optional[str]]`

Return capture provenance only when every merged conversation agrees.

A merged conversation can represent multiple devices. Assigning one source
device to that output would make a cross-device capture appear in the wrong
device-scoped memory view, so mixed or missing provenance stays unknown.

### `_sync_source_task_reminder(*, user_id: str, action_item_id: str, description: str, completed: bool, due_at: Any) -> None`

Lazily resolve FCM reminder sync so merge cleanup does not import it until needed.

``utils.notifications`` pulls Firebase Admin and token lookup. Constructing that
stack at call time is what sent hermetic sync-bridge tests to the GCE metadata
server after #15177 imported it unconditionally. Resolve it only when an open
dated task actually needs a cancel, and keep the name on this module so tests
can inject a fake without widening the network fence.

### `_cancel_open_dated_task_reminders(uid: str, items: List[Dict]) -> None`

Best-effort cancel of client-scheduled reminders for rows just deleted.

Isolated from the task-store mutation: a delivery failure must not fail merge
or sync-bridge cleanup after the rows are already gone. Same split as
``process_conversation._write_action_items``.

### `_purge_rederive_priors(uid: str, conversation_ids: list) -> None`

### `_delete_conversation_and_related_data(uid: str, conversation_id: str, *, on_authoritative_retraction: Optional[Callable[[], None]] = None, historical_source_ids: Optional[Set[str]] = None, retain_capture: bool = False, purge_sync_sources: bool = True, merged_into: Optional[str] = None) -> None`

Delete a conversation and all its generated/related data.

Deletes:
- Memories linked to this conversation
- Action items linked to this conversation (standalone collection)
- Photos subcollection
- Audio chunks in GCS
- Vector embedding
- Conversation document

### `_handle_merge_failure(uid: str, conversation_ids: List[str], *, merged_conversation_id: Optional[str] = None, failure_phase: MergeFailurePhase = MergeFailurePhase.BEFORE_SOURCE_DELETION) -> None`

Handle merge failure by resetting conversation statuses.

Since source conversations were set to 'merging' status, we need to
reset them back to 'completed' so the user can try again or continue using them.

Before any source deletion, a processed merged target may be retracted and
removed so duplicate memory sets cannot survive beside restored sources.
After source deletion has started (even partially), the merged target is
preserved and the failure is surfaced in logs.
