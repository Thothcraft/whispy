# `utils.phone_calls`

<small>`utils/phone_calls.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/phone_calls.py)</small>

Phone call quota resolution + gate.

Paid-plan users always pass. Free-plan users are metered against
``phone_call_config``'s ``free_plan`` block and their monthly usage counter
in ``phone_call_usage``.

Setting ``free_plan.monthly_call_limit`` to 0 makes the feature paid-only
again (same behavior as before this module existed); the quota snapshot
returned to the client in that case reports ``has_access = False``.

## class `QuotaSnapshot`

### `__init__(self, plan: Optional[PlanType], is_paid: bool, monthly_limit: Optional[int], monthly_used: int, max_duration_seconds: Optional[int], allowed_countries: List[str], reset_at: int)`

### `has_access(self) -> bool`

`@property`

True iff the user can currently place a call under this plan.

### `remaining(self) -> Optional[int]`

`@property`

### `to_client_dict(self) -> Dict[str, Any]`

## Functions

### `countries_from_e164(number: str) -> FrozenSet[str]`

Best-effort ISO-2 lookup from an E.164 number.

Returns the set of ISO-2 codes that share the matched dial prefix. The
number passes an allowlist check if any element of that set is allowed.
Empty set means "unknown" — fail-safe, always blocked when an allowlist
is configured.

### `country_from_e164(number: str) -> Optional[str]`

Back-compat: return a representative ISO-2 for ``number`` if known.

Prefer ``countries_from_e164`` when checking allowlists — it returns the
full set so shared dial prefixes (notably +1 for US + CA) don't silently
pick one country over another.

### `get_quota_snapshot(uid: str) -> QuotaSnapshot`

Resolve the user's plan + config + current usage into a snapshot.

### `reserve_phone_call_quota(uid: str) -> QuotaSnapshot`

Resolve plan/config and reserve one free-tier call slot atomically.

### `check_call_access(uid: str) -> QuotaSnapshot`

Raise 402/403 if the user cannot access the phone call feature.

Returns the snapshot so callers can reuse it (e.g. for max-duration
enforcement on the TwiML response).

### `check_destination_allowed(snapshot: QuotaSnapshot, to_number: str) -> None`

Reject destinations outside the allowlist. No-op if allowlist is empty
or the caller is on a paid plan.
