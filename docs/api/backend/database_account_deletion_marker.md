# `database.account_deletion_marker`

<small>`database/account_deletion_marker.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/account_deletion_marker.py)</small>

Single Firestore plane for the account_deletions/{uid} marker.

Writers (the deletion executor) and readers (the auth fence) must resolve the
same database. The marker is stored on the customer data plane; a compute-plane
default on desktop-backend is a clean miss that reopens a deleting account.

## Functions

### `account_deletion_firestore_client(*, firestore_client: Any | None = None) -> Any`

The Firestore client that owns account_deletions/{uid}.

Injected clients are for tests. Production always pins the data plane so a
compute-plane fallback cannot silently miss the marker. If the data plane
cannot be resolved, this raises and the auth fence maps that to HTTP 503.

### `account_deletion_collection(*, firestore_client: Any | None = None) -> Any`

### `account_deletion_document(uid: str, *, firestore_client: Any | None = None) -> Any`

### `get_user_deletion_wipe_status(uid: str, *, firestore_client: Any | None = None) -> str | None`

Negative-only cache, generation-fenced by every marker writer.

### `account_deletion_blocks_user_work(uid: str, *, firestore_client: Any | None = None) -> bool`

Shared fail-closed predicate for per-user background and public work.

Keep this aligned with the normal account access fence: only explicitly
restored/pre-acceptance statuses permit work. An unavailable authority
raises so callers cannot silently process a deleting account.

### `read_account_deletion_marker(uid: str, *, firestore_client: Any | None = None) -> dict[str, Any] | None`

Full marker payload for the owner-facing deletion-status surface.

Uncached direct read: it is a cold, owner-initiated endpoint and the
grace window fields (``wipe_due_at``) must be exact at read time.

## Internal functions

### `_s4_read_deletion_status(uid: str, *, firestore_client: Any | None = None) -> str | None`
