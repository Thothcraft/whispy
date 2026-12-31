# `utils.conversations.smart_merge_audit`

<small>`utils/conversations/smart_merge_audit.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/smart_merge_audit.py)</small>

Bounded false-merge signals around smart merge; never changes a merge or deletion outcome.

``record_survivor_deleted`` runs after a survivor's purge
(``merge_conversations.delete_conversation_with_sync_sources``) on the row that
function already read: no extra Firestore read. Age is measured from the
survivor's ``smart_merge.last_merged_at``; survivors merged before that stamp
existed fall back to the end of their newest ledger fragment, which is when
that donor finished (its absorb follows within the finalization job).

Deliberately left out: an unmerge counter (no unmerge tool ships here).

**`_AGE_BUCKETS`** = `((3600, 'lt_1h'), (86400, 'lt_24h'), (7 * 86400, 'lt_7d'))`


## Functions

### `survivor_age_bucket(row: Mapping[str, Any], *, now: Optional[datetime] = None) -> Optional[str]`

The bounded age bucket of a live survivor row, or ``None`` for any other row.

### `record_survivor_deleted(uid: str, conversation_id: str, row: Mapping[str, Any]) -> None`

Never raises.

## Internal functions

### `_merged_at(state: Mapping[str, Any]) -> Optional[datetime]`
