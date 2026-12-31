# `utils.memory.retraction_scope`

<small>`utils/memory/retraction_scope.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/retraction_scope.py)</small>

Whether a source's canonical retraction is currently required and possible.

Retraction runs through the canonical replace boundary, which
``_require_canonical_intake_enabled()`` fences whenever ``MEMORY_MODE`` is not
write/read. Callers that must delete a conversation therefore have to tell
"there is nothing to retract" apart from "retraction is broken": the first is
safe to skip, the second must abort so live memories are never left pointing at
a deleted conversation.

The fence closes *intake*, so a conversation ingested while it was closed has
nothing to retract in the first place. These are the unfenced reads that decide.

## Functions

### `canonical_intake_is_fenced() -> bool`

Whether the deployment-wide fence currently blocks canonical mutations.

### `historical_source_conversation_ids(uid: str, *, memory_service: MemoryService) -> Set[str]`

Conversation ids referenced by the user's live historical memories.

One pass, reusable. Merge deletes several sources in a row and would
otherwise rescan the whole history per source; the heavy cohort reaches
~6.3k live rows (13 pages), so that is 13 page reads per source instead of
13 for the whole merge.

### `source_retraction_is_a_noop(uid: str, conversation_id: str, *, memory_service: MemoryService, db_client: Any, historical_source_ids: Optional[Set[str]] = None) -> bool`

Whether retracting this source would tombstone nothing at all.

Covers everything ``MemoryService.retract_conversation_memories`` touches,
not just the canonical cohort: it also tombstones historical live records
whose ``conversation_id`` or evidence names the source. A source with
historical rows but no canonical items still has evidence that would be left
dangling, so it is not a no-op.

Streams the history with ``iter_all_live`` rather than ``all_live``: the
latter is documented for explicit export and materializes and sorts every
live row. Only the first match matters here.

### `canonical_commit_epoch(uid: str, *, db_client: Any) -> Optional[Tuple[Any, ...]]`

A value that changes whenever canonical state for ``uid`` advances.

``memory_state/head`` is written by the canonical apply boundary, so its
generation/sequence/commit id move on every committed canonical write.

Returns ``None`` when the epoch cannot be established. Only a *missing* head
is a knowable stable state — that is the normal shape for an account with no
canonical memories, which is the case this module exists to allow. Every
other failure, a transient read error most of all, means the epoch is
unknown: comparing two unknowns for equality would read as "nothing changed"
and hand back a skip during exactly the outage where we can least justify
one. Callers must treat ``None`` as "do not skip".

### `retraction_can_be_skipped(uid: str, conversation_id: str, *, memory_service: MemoryService, db_client: Any, historical_source_ids: Optional[Set[str]] = None) -> bool`

Skip retraction only while the fence is closed and there is nothing to retract.

With intake enabled, retraction works and a source write can land between
this check and the delete, so the caller must always retract and let a real
failure abort. The ``and`` short-circuits, so the history scan never runs on
the healthy path.

Two staleness guards around the scope reads, because "the scope is empty"
is only safe if it was still empty when the decision was made:

* the fence is re-read, so a fence that opened during the reads refuses the
  skip rather than acting on a snapshot taken under the old mode;
* the canonical commit epoch is captured before and compared after, so a
  write that was already in flight against the pre-fence mode and commits
  during the reads is caught even though the fence never moved. An epoch
  that cannot be established at either end refuses the skip rather than
  comparing two unknowns and calling them equal.

Neither makes check-and-delete atomic — that needs a transaction spanning
the memory store and the conversation document. They bound the window to
"nothing canonical committed while we looked".
