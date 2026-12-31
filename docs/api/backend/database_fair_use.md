# `database.fair_use`

<small>`database/fair_use.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/fair_use.py)</small>

Firestore CRUD for fair-use tracking.

Required Firestore composite indexes (create before deploying):

1. Collection group: fair_use_state
   Fields: stage (Ascending), updated_at (Descending)
   Scope: Collection group
   Used by: get_flagged_users() — admin dashboard

2. Collection group: fair_use_events
   Fields: case_ref (Ascending)
   Scope: Collection group
   Used by: lookup_case(), get_public_case_status() — case reference lookup

Create via gcloud:
  gcloud firestore indexes composite create --project=<PROJECT> \
    --collection-group=fair_use_state \
    --query-scope=collection-group \
    --field-config=field-path=stage,order=ascending \
    --field-config=field-path=updated_at,order=descending

  gcloud firestore indexes composite create --project=<PROJECT> \
    --collection-group=fair_use_events \
    --query-scope=collection-group \
    --field-config=field-path=case_ref,order=ascending

## Functions

### `get_fair_use_state(uid: str) -> Dict[str, Any]`

Get the current fair-use enforcement state for a user.

### `update_fair_use_state(uid: str, updates: Dict[str, Any]) -> None`

Update fair-use state atomically.

### `set_fair_use_stage(uid: str, stage: str, **kwargs: Any) -> None`

Set enforcement stage with optional extra fields.

### `update_fair_use_state_if_unchanged(uid: str, expected: Dict[str, Any], updates: Dict[str, Any], *, firestore_client: Any = None) -> tuple[Dict[str, Any], bool]`

Persist read-time decay only if the authoritative state has not changed.

A concurrent escalation or deadline renewal wins over a stale reader. Return
the authoritative row and whether this caller committed the update, so only
committed transitions emit decay telemetry.

### `renew_fair_use_warning(uid: str, updates: Dict[str, Any], *, entry_updates: Dict[str, Any], firestore_client: Any = None) -> tuple[Dict[str, Any], Dict[str, Any]]`

Renew a warning or re-enter it after concurrent decay, preserving higher stages.

Return the transaction's before/after rows so escalation records the action
it actually committed, rather than the stage it read before the transaction.

### `create_fair_use_event(uid: str, event_data: Dict[str, Any]) -> str`

Create a new fair-use violation event. Returns the event ID.

### `get_fair_use_events(uid: str, limit: int = 50) -> List[Dict[str, Any]]`

Get recent fair-use events for a user, newest first.

### `get_violation_counts(uid: str) -> Dict[str, int]`

Count violations in the last 7 and 30 days.

### `resolve_fair_use_event(uid: str, event_id: str, admin_uid: str, notes: str = '') -> None`

Mark a fair-use event as resolved by admin.

### `reset_fair_use_state(uid: str, admin_uid: str) -> None`

Reset a user's fair-use state to clean (admin action).

### `get_flagged_users(stage_filter: Optional[str] = None, limit: int = 100) -> List[Dict[str, Any]]`

Get users with active fair-use enforcement, for admin dashboard.

## Internal functions

### `_generate_case_ref() -> str`

Generate a human-readable case reference like FU-A1B2C3D4E5F6.

Uses 12 hex chars from UUID4 (16^12 ≈ 281 trillion possibilities),
safe for public unauthenticated lookup without enumeration risk.
