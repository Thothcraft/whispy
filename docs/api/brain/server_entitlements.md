# `server.entitlements`

<small>`server/entitlements.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/entitlements.py)</small>

Centralized plan entitlements for ThothCraft.

Single source of truth for what each subscription plan allows.
All feature gating must go through this module — never scatter
``user.plan == "..."`` conditionals across endpoints.

Plans
-----
free     : functionally capable; 10 devices, no raw-data download,
           rolling retention of the most recent 400 minutes,
           200 hosted-inference calls/month.
home     : 5 devices, cloud storage + data download/export bounded by
           the Supabase project budget, 5,000 hosted-inference calls/month.
pro      : Thothcraft Pro (omi-style single paid plan); research
           features, 25 devices. See server/plans.py for allocations.
research : (deprecated, existing subscribers) 10 devices, larger cloud storage share, datasets, Labs,
           notebook submission/grading, full SDK use,
           20,000 hosted-inference calls/month.

``inference_quota`` = hosted model calls per UTC calendar month (None
= unlimited), enforced by ``server.inference_auth``; the provisional
values here are placeholders for the paid-inference phase and can be
overridden deployment-wide via ``INFERENCE_MONTHLY_QUOTA``.

Supabase budget
---------------
Per-plan ``storage_bytes``/``monthly_egress_bytes`` are sized relative to
the backing Supabase project's quota, which is the real hard limit. The
deployment below is a **free** project (500 MB database, 1 GB Storage,
~5 GB/month egress), so plan caps are small fractions of the project
budget and ``server.storage`` additionally enforces project-wide ceilings
so one account can never push the project itself over quota. Override
the project budgets via env when the Supabase plan changes:

* ``SUPABASE_PROJECT_STORAGE_BYTES`` — total Storage budget (default 1 GiB)
* ``SUPABASE_MONTHLY_EGRESS_BUDGET_BYTES`` — total monthly egress budget
  (default 4 GiB, margin under the ~5 GB free allowance)
* ``SUPABASE_DB_BUDGET_BYTES`` — database size budget (default 460 MiB)

**`GB`** = `1024 ** 3`

**`MB`** = `1024 ** 2`

**`PROJECT_STORAGE_BUDGET_BYTES`** = `int(os.getenv('SUPABASE_PROJECT_STORAGE_BYTES', str(1 * GB)))`

**`PROJECT_MONTHLY_EGRESS_BUDGET_BYTES`** = `int(os.getenv('SUPABASE_MONTHLY_EGRESS_BUDGET_BYTES', str(4 * GB)))`

**`PROJECT_DB_BUDGET_BYTES`** = `int(os.getenv('SUPABASE_DB_BUDGET_BYTES', str(460 * MB)))`

**`DEFAULT_PLAN`** = `'free'`

**`PLAN_ALIASES`** = `{'researcher': 'research'}`


## Functions

### `normalize_plan(plan: Optional[str]) -> str`

Map legacy/alias plan names to a canonical plan key.

### `get_entitlements(user: User) -> Dict[str, Any]`

Return the entitlement dict for a user's current plan.

### `has_entitlement(user: User, feature: str) -> bool`

Boolean check for a single entitlement flag.

### `require_entitlement(feature: str) -> Callable`

FastAPI dependency factory: 403 unless the user's plan grants `feature`.

Usage::

    @router.get("/labs")
    async def list_labs(user: User = Depends(require_entitlement("labs"))):
        ...

### `check_device_limit(user: User, current_device_count: int) -> None`

Raise 403 if registering/pairing another device would exceed the plan.

### `check_space_limit(user: User, current_space_count: int) -> None`

Raise 403 if creating another space would exceed the plan.

### `check_download_allowed(user: User) -> None`

Raise 403 if the plan does not allow raw-data download/export.

### `check_storage_quota(user: User, used_bytes: int, incoming_bytes: int = 0) -> None`

Raise 413 if a byte-quota plan would be exceeded.

Free is bounded by minute retention instead of bytes, so this is a no-op
for plans where ``storage_bytes`` is None.
