# `database.wrapped`

<small>`database/wrapped.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/wrapped.py)</small>

Database operations for Wrapped (yearly recap) stored in users/{uid}/wrapped/{year}.

**`WRAPPED_COLLECTION`** = `'wrapped'`


## class `WrappedStatus`

- **`NOT_GENERATED`** = `'not_generated'`
- **`PROCESSING`** = `'processing'`
- **`DONE`** = `'done'`
- **`ERROR`** = `'error'`

## Functions

### `get_wrapped(uid: str, year: int) -> Optional[Dict[str, Any]]`

Get the wrapped document for a user and year.

Args:
    uid: User ID
    year: Year (e.g., 2025)

Returns:
    Wrapped document data or None if not found

### `create_wrapped(uid: str, year: int) -> Dict[str, Any]`

Create a new wrapped document with status=processing.

Args:
    uid: User ID
    year: Year (e.g., 2025)

Returns:
    The created wrapped document data

### `update_wrapped_status(uid: str, year: int, status: str, result: Optional[Dict[str, Any]] = None, error: Optional[str] = None) -> bool`

Update the status of a wrapped document.

Args:
    uid: User ID
    year: Year (e.g., 2025)
    status: New status (processing, done, error)
    result: Result payload (only when status=done)
    error: Error message (only when status=error)

Returns:
    True if updated successfully

### `update_wrapped_progress(uid: str, year: int, progress: Dict[str, Any]) -> bool`

Update the progress of a wrapped generation (heartbeat).

Args:
    uid: User ID
    year: Year (e.g., 2025)
    progress: Progress info (e.g., {"step": "computing_stats", "pct": 0.5})

Returns:
    True if updated successfully

### `reset_wrapped_for_regeneration(uid: str, year: int) -> Dict[str, Any]`

Reset a stuck or errored wrapped document for regeneration.

Args:
    uid: User ID
    year: Year (e.g., 2025)

Returns:
    The updated wrapped document data

### `is_wrapped_stuck(wrapped_data: Dict[str, Any], stale_minutes: int = 15) -> bool`

Check if a wrapped generation is stuck (no heartbeat for stale_minutes).

Args:
    wrapped_data: The wrapped document data
    stale_minutes: Minutes after which a processing job is considered stuck

Returns:
    True if the job appears stuck

## Internal functions

### `_typed_doc(doc: Any) -> Dict[str, Any]`

### `_wrapped_doc_ref(uid: object, year: object)`

users/{uid}/wrapped/{year} — a valid doc path needs a safe uid and a
sane 4-digit year. An empty uid makes users//wrapped/2025 (a collection
path, not a doc); a '/'/'\'/traversal/control-char uid splits into a
subcollection path or reads an unintended location; an arbitrary year
makes a malformed doc id. Reject all before they reach Firestore.

### `_coerce_timestamp(value: Any) -> Optional[datetime]`
