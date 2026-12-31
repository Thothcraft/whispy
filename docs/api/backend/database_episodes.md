# `database.episodes`

<small>`database/episodes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/episodes.py)</small>

Episode overlay storage: ``users/{uid}/episodes`` plus ``users/{uid}/episode_links``.

An episode document never holds transcript: it lists conversation ids and the
compact running state. Everything derived from speech (topic, bullets, people,
open questions, provisional items, moment headings) is sealed with the user's
key in one ``content`` field; timing, status and ids stay queryable.

``episode_links/current`` points at the open episode and
``episode_links/{conversation_id}`` maps a conversation to its episode, so
every read is a document get: no collection query and no composite index.
The account-deletion purge removes the whole ``users/{uid}`` subtree.

Consumed unplaced-segment ids live in their own sharded per-conversation
documents (``database.episode_receipts``), never in the episode document, and
are written inside the episode transactions below so a receipt exists exactly
when the state that consumed the segment was stored.

Writes are compare-and-swap on ``state_version`` inside a transaction. The
model call that produces a state happens outside the transaction; a lost race
returns ``EpisodeConflict`` and the caller decides whether to retry.

**`CURRENT`** = `'current'`

**`LAST_CLOSED`** = `'last_closed'`

**`CONTENT_FIELDS`** = `('title', 'bullets', 'lede', 'follow_ups', 'people', 'open_questions', 'provisional_items', 'moments')`

**`MEMBERSHIP_BATCH_LIMIT`** = `50`

**`_KEPT_ON_DISCARD`** = `('moments', 'provisional_items')`

**`SYNCED_F_MEMBER_LIMIT`** = `3`


## class `EpisodeConflict(RuntimeError)`

The open episode or its state version changed since the caller read it.

## class `MembershipLink(dict)`

Link data plus the reverse field read in the same transaction.

- **`conversation_episode_id`** = `Any`

## Functions

### `new_episode_id() -> str`

### `seal(uid: str, episode: Mapping[str, Any]) -> dict[str, Any]`

Move speech-derived fields into the encrypted ``content`` blob.

### `unseal(uid: str, raw: Optional[Mapping[str, Any]]) -> Optional[dict[str, Any]]`

### `get_episode(uid: str, episode_id: str, *, firestore_client: Any = None, follow_redirects: bool = True) -> Optional[dict[str, Any]]`

### `get_home_episode_snapshots(uid: str, ids: Sequence[str], *, firestore_client: Any = None) -> dict[str, dict[str, Any]]`

One fixed-budget batch of exact snapshots; never follow merge redirects.

### `get_episode_membership_snapshot(uid: str, episode_id: str, *, firestore_client: Any = None) -> Optional[dict[str, Any]]`

One exact metadata read for bounded safety checks; never decode content or follow redirects.

### `get_episode_owner_snapshot(uid: str, conversation_id: str, *, firestore_client: Any = None) -> Optional[dict[str, Any]]`

At most two exact owner-link/episode reads; a redirect stays explicit for the caller.

### `get_current_episode(uid: str, *, firestore_client: Any = None) -> Optional[dict[str, Any]]`

### `get_last_closed_episode(uid: str, *, firestore_client: Any = None) -> Optional[dict[str, Any]]`

A discoverable recap even if its conversation's finalizer has not completed.

### `get_episode_for_conversation(uid: str, conversation_id: str, *, firestore_client: Any = None) -> Optional[dict[str, Any]]`

### `retained_bounds_changed(raw, merged)`

Notes-only CAS updates reuse the bounds already repaired by the discard CAS.

### `retained_bounds(transaction, client, uid, raw, merged)`

Re-read recorded evidence in the discard CAS, including legacy members.

The timeline fence serializes this shrink with live activity and attachment.
Missing live stubs retain their known clocks; missing data is not a discard.

### `record_activity(uid: str, episode_id: str, conversation_id: str, at: datetime, *, firestore_client: Any = None) -> Optional[datetime]`

### `read_memberships(transaction, client, uid, conversation_ids, *, admit_conversation_id = None)`

### `write_memberships(transaction, client, uid, episode_id, members, arrival_at)`

The reverse field and overlay link commit with the same membership CAS.

Missing live stubs are not fabricated: their create transaction adopts the
already-written link. Captures crossing a cap keep their starting owner; the
storage guard rejects another extant owner before these writes.

### `duplicate_memberships_match(uid, owner, conversation_ids, *, firestore_client = None)`

Only current owner/link/reverse proof may suppress a duplicate repair CAS.

### `write_membership(transaction, client, uid, cid, episode_id, ids, exists, previous, arrival_at)`

### `commit_moment(uid: str, *, expected_episode_id: Optional[str], expected_version: Optional[int], new_episode: Optional[Mapping[str, Any]] = None, updates: Optional[Mapping[str, Any]] = None, close_reason: Optional[str] = None, closed_at: Optional[datetime] = None, link_conversation_ids: Sequence[str] = (), segment_receipts: Optional[Mapping[str, Sequence[str]]] = None, firestore_client: Any = None) -> dict[str, Any]`

Either update the open episode (CAS) or close it and open ``new_episode``. Returns the stored state.

``segment_receipts`` records consumed unplaced-segment ids per conversation in the
same transaction, so a receipt exists exactly when the state that consumed it does.

### `reopen_episode(uid: str, episode_id: str, *, expected_version: int, updates: Optional[Mapping[str, Any]] = None, link_conversation_ids: Sequence[str] = (), firestore_client: Any = None) -> Optional[dict[str, Any]]`

Reopen a closed episode as the current one. Returns the live state, or None.

None means the episode is no longer closed, its state version moved on
(``EpisodeConflict`` is raised for that), or another episode is already
current: the caller then attaches without reopening. Only the episode-join
path for a late sync capture reopens; every other close stays final.

### `close_episode(uid: str, episode_id: str, reason: str, *, closed_at: Optional[datetime] = None, extra: Optional[Mapping[str, Any]] = None, expected_activity_at: Optional[datetime] = None, expected_conversation_ids: Optional[Sequence[str]] = None, split_after: Optional[datetime] = None, firestore_client: Any = None, retained_member_window: bool = False, synced_f: bool = False) -> Optional[dict[str, Any]]`

Close a live episode once. Returns the closed state, or None when it was not live.

``expected_conversation_ids`` and ``split_after`` guard a split (``extra`` removes a member): the close
raises ``EpisodeConflict`` unless the membership is still the one planned and no remaining member
recorded past ``split_after``. The caller then decides again from a fresh read.

### `update_episode(uid: str, episode_id: str, *, expected_version: int, updates: Mapping[str, Any], link_conversation_ids: Sequence[str] = (), segment_receipts: Optional[Mapping[str, Sequence[str]]] = None, firestore_client: Any = None, recovery_conversation_id: Optional[str] = None, expected_member_revisions: Optional[Mapping[str, live_members.MemberRevision]] = None) -> dict[str, Any]`

CAS update of any episode (open or closed). Raises ``EpisodeConflict`` on a lost race.

``segment_receipts`` records consumed unplaced-segment ids per conversation in the
same transaction, so a receipt exists exactly when the state that consumed it does.
``expected_member_revisions`` fences snapshot-derived notes against concurrent
member writes using canonical Firestore update times (None asserts absence).

## Internal functions

### `_client(firestore_client: Any = None) -> Any`

### `_episodes(client: Any, uid: str) -> Any`

### `_links(client: Any, uid: str) -> Any`

### `_json_default(value: Any) -> Any`

### `_link_target(client: Any, uid: str, key: str, transaction: Any = None) -> Optional[str]`

### `_closed_fields(reason: str, closed_at: datetime) -> dict[str, Any]`

### `_cleared_notes() -> dict[str, Any]`

Every note field a newly hidden member may have shaped, cleared until the next compose.

### `_merge_state(raw: Mapping[str, Any], updates: Mapping[str, Any]) -> dict[str, Any]`

A notes CAS must not overwrite speech retained while its model call ran.

### `_member_links(before, after, requested)`

### `_check_membership(transaction, client, uid, episode_id, conversation_ids)`

Check ownership in the same read phase as the link write, on every writer.

### `_bounded_activity(episode, at)`

### `_record_activity(transaction: Any, client: Any, uid: str, episode_id: str, conversation_id: str, at: datetime) -> Optional[datetime]`

`@firestore.transactional`

### `_receipt_conversations(segment_receipts: Optional[Mapping[str, Sequence[str]]]) -> list[str]`

The conversations whose receipts this transaction touches (link names are not conversations).

### `_read_receipts(transaction: Any, client: Any, uid: str, segment_receipts: Optional[Mapping[str, Sequence[str]]]) -> dict[str, Optional[dict[str, Any]]]`

Transactional read of each conversation's receipt base document (read phase).

### `_write_receipts(transaction: Any, client: Any, uid: str, segment_receipts: Optional[Mapping[str, Sequence[str]]], existing: Mapping[str, Optional[dict[str, Any]]], now: datetime) -> None`

Record consumed ids in the same transaction as the episode state (write phase).

### `_drop_legacy_receipts(merged: dict[str, Any], segment_receipts: Optional[Mapping[str, Sequence[str]]]) -> None`

Remove the pre-receipts in-document id lists this write migrated to their own documents.

### `_commit(transaction: Any, client: Any, uid: str, expected_episode_id: Optional[str], expected_version: Optional[int], close_reason: Optional[str], closed_at: Optional[datetime], new_episode: Optional[Mapping[str, Any]], updates: Mapping[str, Any], link_conversation_ids: Sequence[str], segment_receipts: Optional[Mapping[str, Sequence[str]]] = None) -> dict[str, Any]`

`@firestore.transactional`

### `_reopen(transaction: Any, client: Any, uid: str, episode_id: str, expected_version: int, updates: Mapping[str, Any], link_conversation_ids: Sequence[str]) -> Optional[dict[str, Any]]`

`@firestore.transactional`

### `_member_recorded_after(raw: Mapping[str, Any], extra: Mapping[str, Any], split_after: datetime) -> bool`

Whether a member that stays in the episode after this split recorded past ``split_after``.

Read from the transaction's own snapshot, so a member that attached between the split's planning
and this close is seen rather than erased.

### `_close(transaction: Any, client: Any, uid: str, episode_id: str, reason: str, closed_at: datetime, extra: Mapping[str, Any], expected_activity_at: Optional[datetime], expected_conversation_ids: Optional[Sequence[str]] = None, split_after: Optional[datetime] = None, retained_member_window: bool = False, synced_f: bool = False) -> Optional[dict[str, Any]]`

`@firestore.transactional`

### `_moves_closed_episode(raw, merged)`

A notes write on a closed episode moves nothing, so older overlaps must not refuse it.

### `_update(transaction: Any, client: Any, uid: str, episode_id: str, expected_version: int, updates: Mapping[str, Any], link_conversation_ids: Sequence[str], segment_receipts: Optional[Mapping[str, Sequence[str]]] = None, recovery_conversation_id: Optional[str] = None, expected_member_revisions: Optional[Mapping[str, live_members.MemberRevision]] = None) -> dict[str, Any]`

`@firestore.transactional`
