# `database.sync_conversation_snapshot`

<small>`database/sync_conversation_snapshot.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_conversation_snapshot.py)</small>

Detached, operation-local redirect snapshot; never a mutation authority.

## class `SyncConversationSnapshot`

Decorators: `dataclass(frozen=True)`

- **`conversation_id`** = `str`
- **`document`** = `Any`

### `to_dict(self) -> dict`

## Functions

### `resolve_snapshot(uid: str, conversation_id: str, *, client_factory: Callable[[], Any], max_hops: int = 16) -> SyncConversationSnapshot | None`

`@memoize_resolve`

Check every deletion marker and owner/path before returning the survivor.

A new sync-job invocation always reads fresh documents. With the read
lever enabled, discovery results may repeat within that job only. Mutation
transactions and later deliveries must still establish fresh authority.

### `read_redirected(uid: str, conversation_id: str, *, client_factory: Callable[[], Any], hydrate: Callable[..., dict | None], read_current: Callable[..., dict | None], read_site: Any) -> dict | None`

Hydrate one resolved owner read, retaining the path id for legacy rows.
