# `database.capture_groups`

<small>`database/capture_groups.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/capture_groups.py)</small>

Capture groups: one event recorded by several capture surfaces (#3244).

A capture group records that conversations from different surfaces (desktop,
pendant, phone...) captured the same real-world event, confirmed by shared speech.
Grouping is metadata only: no transcript, summary, or derived effect changes,
and every member remains a complete conversation of its own.

Storage: every member document carries the same ``capture_group`` record
(``id``, ``primary_id``, ``revision``, ``members``). The group id is minted
independently of any member, so the usual primary (the longest window) can change
without changing the event's identity. Legacy desktop/pendant call groups remain
readable; new membership is shared-speech only.
``capture_group_exclusions`` holds conversation ids a person separated from this one; they never regroup.
``capture_group_closed`` marks a conversation being deleted: it leaves its group
and can never join one again, which fences a concurrent finalizer.

This module is the only writer of these fields. Processing writes strip
``capture_group`` (see ``database.conversations``), so a stale in-memory
conversation cannot clobber membership.

**`CAPTURE_GROUP_FIELD`** = `'capture_group'`

**`EXCLUSIONS_FIELD`** = `'capture_group_exclusions'`

**`CLOSED_FIELD`** = `'capture_group_closed'`

**`MAX_GROUP_MEMBERS`** = `12`

**`_LEGACY_CALL_GROUP_KIND`** = `'desktop_pendant_call'`

**`_CONVERSATIONS`** = `'conversations'`

**`DUPLICATE_HINT_FIELDS`** = `('duplicate_capture_of', 'cross_device_duplicate')`


## Functions

### `preserve_duplicate_hint(write_data: dict, existing: Mapping[str, Any]) -> None`

Keep the cross-device duplicate hint that a processor snapshot predates.

``database.conversations.link_duplicate_capture`` is the only writer of these
``external_data`` keys, and it can commit between a processor's read and its
merge write: from-segments re-persists its in-memory conversation right after
processing linked it. A merge carrying ``external_data`` without the hint
(``None`` for a fresh upload) would erase it, and smart merge's
``user_managed`` fence with it.

### `transcript_fingerprint(row: Optional[Mapping[str, Any]]) -> Optional[str]`

Digest of the transcript exactly as stored (still encrypted/compressed).

Shared-speech confirmation reads decrypted text outside the transaction;
comparing this digest inside it proves the transcript that was confirmed is
still the one on disk. Membership writes never change it.

### `join_capture_group(uid: str, first_id: str, second_id: str, evidence: dict, *, expected_windows: Optional[Mapping[str, tuple[Any, Any]]] = None, expected_fingerprints: Optional[Mapping[str, Optional[str]]] = None, expected_group_revision: Optional[int] = None, join_guard: Optional[Callable[[Mapping[str, Any], Any, Any], bool]] = None, quality_ranker: Optional[Callable[[Mapping[str, Any]], tuple]] = None, firestore_client = None) -> Optional[str]`

Put two confirmed captures in one group; return the group id.

A new pair founds a group; a capture joins an existing group through one of
its members. Two captures already in different groups are left alone:
pairwise shared speech is not transitive event identity, so bridging two
groups needs stronger evidence than one pair. Every member is re-read in
the transaction: deleted, closed, or departed members are pruned from the
record, and a discard or deletion of either capture fences the write.
``expected_windows`` and ``expected_fingerprints`` fence capture-window and
transcript changes after the evidence was gathered. ``expected_group_revision=0`` requires an ungrouped pair; a positive value
fences the existing membership used for group-wide speech confirmation.
Ordinary callers may supply ``join_guard`` to recheck eligibility for all
members on transaction snapshots before any membership write.

### `leave_capture_group(uid: str, conversation_id: str, *, sticky: bool, close: bool = False, firestore_client = None) -> bool`

Remove one conversation from its group.

``sticky`` records the person's decision that this capture is a different
event from every current member, so later finalizations never regroup them.
``close`` (deletion) also makes the conversation unjoinable in the same
transaction, so a finalizer racing the delete cannot regroup it.
A group left with one member dissolves. Returns whether anything changed.

## Internal functions

### `_aware(value: Any) -> Optional[datetime]`

### `_source(row: Mapping[str, Any]) -> Optional[str]`

### `_member(conversation_id: str, row: Mapping[str, Any], evidence: Optional[dict] = None) -> dict`

### `_primary_rank(member: Mapping[str, Any]) -> tuple`

### `_record(group_id: str, members: list[dict], revision: int) -> dict`

### `_live(row: Optional[Mapping[str, Any]]) -> bool`

### `_joinable(row: Optional[Mapping[str, Any]]) -> bool`

### `_excludes(row: Mapping[str, Any], other_ids: set[str]) -> bool`

### `_snapshots_match(rows: Mapping, windows: Mapping, fingerprints: Mapping) -> bool`
