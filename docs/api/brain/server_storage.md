# `server.storage`

<small>`server/storage.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/storage.py)</small>

Server-side cloud storage accounting.

Quota is always computed from owned objects in the database — never
from client-reported values. Counted objects:

* ``File`` rows (portal uploads, stored content)
* ``DeviceFile`` rows flagged ``on_cloud`` (synced device captures)
* ``TrainedModel.size_bytes`` (user-trained models)

On top of per-plan quotas this module enforces *project-wide* ceilings
sized to the backing Supabase project's quota (free tier: 1 GB Storage,
~5 GB/month egress, 500 MB database). The project ceiling is the real
hard limit — exceeding it suspends the project for every account, so it
is checked first. Budgets come from ``server.entitlements`` and are
env-overridable.

**`WARN_THRESHOLD`** = `0.9`

**`EGRESS_KIND`** = `'egress'`


## Functions

### `user_storage_bytes(db: Session, user: User) -> int`

Total cloud bytes owned by the user, computed server-side.

### `project_storage_bytes(db: Session) -> Optional[int]`

Total bytes held in Supabase Storage across all accounts.

``storage.objects`` lives in the same Postgres as the app tables on a
Supabase deployment; returns None on non-Supabase databases so the
caller can skip the project guard.

### `project_db_bytes(db: Session) -> Optional[int]`

Current database size in bytes (None when unsupported).

### `user_monthly_egress_bytes(db: Session, user: User) -> int`

Metered egress for this user in the current UTC month.

### `project_monthly_egress_bytes(db: Session) -> int`

Metered egress across all users in the current UTC month.

### `record_egress(db: Session, user_id: int, byte_count: int, *, source: str = 'api', device_id: str = 'cloud') -> None`

Ledger one served-download byte count into ``api_usage``.

### `effective_storage_quota(db: Session, user: User) -> Optional[int]`

The user's byte quota clamped to the remaining project budget.

A plan cap larger than what the Supabase project can still hold is
meaningless — the project budget always wins.

### `storage_status(db: Session, user: User) -> Dict[str, Any]`

Usage/quota summary for the user's plan.

### `check_upload_allowed(db: Session, user: User, incoming_bytes: int = 0) -> None`

Raise 413 when the upload would exceed the storage budget.

Checks the *project* Supabase Storage ceiling first (the hard quota
that would suspend the whole deployment), then the per-plan quota.
Free has no byte quota (bounded by minute retention) — always allowed.
Local device storage is never affected; this only gates cloud uploads.

### `check_egress_allowed(db: Session, user: User, incoming_bytes: int = 0) -> None`

Raise 429 when a download would exceed the monthly egress budget.

Project budget (Supabase egress allowance) is checked first, then the
plan's ``monthly_egress_bytes``. Metering lives in ``api_usage`` rows
written by :func:`record_egress`.

## Internal functions

### `_month_start_epoch() -> float`

### `_egress_rows(db: Session, user_id: Optional[int] = None) -> list`

### `_meta_bytes(meta: Optional[str]) -> int`
