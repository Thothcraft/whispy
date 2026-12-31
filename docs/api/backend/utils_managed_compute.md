# `utils.managed_compute`

<small>`utils/managed_compute.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/managed_compute.py)</small>

Request-scoped authorization for Omi-billed (managed) LLM compute.

Every managed call resolves ``(uid, feature, funding_owner)`` to a ``Decision``
before model resolution. Fail closed: missing config, mapping, or entitlement is
an explicit deny, never a silent fall-through to luna or a live key.

The one fail-open is plan *identification* (Target 3): a lookup error for a
known feature keeps paid-path quotas so a Firestore blip cannot strip a paid
user. Unknown features still deny. Every other dependency error denies with
``authorization_unavailable``.

Every terminal ``Decision`` from ``authorize_managed_compute`` emits one INFO line,
``managed_compute_decision``, including allows. That line is uid-less: no shared
pseudonym helper is in scope here, and the plan fields are what a deny histogram
needs. Exception paths keep their existing WARNINGs; the decision line stays INFO.

The free allowlist is this module's frozenset plus the ``chat_`` prefix rule.
Plan identity comes from ``users_db.get_user_valid_subscription`` and
``config.plan_catalog.PAID_PLAN_TYPES``; an unrecognized or malformed plan
value is *not* basic — it is the bounded identification fail-open
(``plan_unknown_fail_open``). Inactive ``None`` from the lookup stays basic.
BYOK reuses ``users_db.is_byok_active`` plus the request-scoped helpers in
``utils.byok`` and ``utils.subscription.request_has_llm_byok_key``. ``system``
is uid-less background work: a system claim with a uid is denied
(``system_uid_forbidden``); omi/byok without a uid is ``uid_required``. No
quota or allowlist is read from the environment.

**`_UNAVAILABLE_REQUEST_ID`** = `'none'`

**`_LOG_FIELD_MAX`** = `80`

**`_LOG_FIELD_EXTRA`** = `'_.:-'`

**`FREE_ALLOWLIST_PREFIX`** = `'chat_'`


## class `Decision`

The one answer to "may this request spend Omi-billed (or BYOK) compute?".

``plan`` is ``None`` only when the plan could not be identified (system
work, unknown feature, fail-open identification, junk on the BYOK path,
or a deny that never needed it). ``reason`` is a low-cardinality label
from ``DECISION_REASONS``.

Decorators: `dataclass(frozen=True)`

- **`allowed`** = `bool`
- **`reason`** = `str`
- **`feature`** = `str`
- **`funding_owner`** = `str`
- **`plan`** = `PlanType | None`
- **`plan_resolved`** = `bool`

### `raise_if_denied(self) -> Decision`

### `as_dict(self) -> dict[str, Any]`

## class `ManagedComputeDenied(Exception)`

Explicit deny for a managed-compute request. Callers (S2) map this to 402.

### `__init__(self, decision: Decision)`

## class `_PlanNotIdentified(Exception)` *(internal)*

A subscription was present but its plan value is not a known PlanType.

## Functions

### `request_carries_validated_byok_key(feature: str) -> bool`

True when this request carries a validated key for the feature's selected provider.

Reuses the existing helpers; does not re-implement fingerprint checks.
A feature can have a company-paid Luna route and retain a different
provider in its BYOK profile. Either exact feature provider may fund the
request; a key for an unrelated provider cannot.

### `authorize_managed_compute(uid: str | None, feature: str, funding_owner: str, *, subscription: Any = _UNRESOLVED, byok_active: Any = _UNRESOLVED) -> Decision`

Allow or deny one managed-compute request. Never raises.

``subscription`` / ``byok_active`` let a caller that has already read the
valid subscription (``None`` when there is none) and BYOK enrolment pass
them in so this answer and the caller's snapshot come from the same reads.

Emits exactly one ``managed_compute_decision`` INFO line for the terminal
``Decision`` (allow and deny). The uid is not logged.

### `funding_owner_for_feature(feature: str) -> str`

``byok`` only when this request carries a validated key for ``feature``'s provider.

Reuses ``request_carries_validated_byok_key`` so the only dynamic
``get_provider(feature)`` site stays inside this module. Called only from
inside an injected ``decision_for`` closure so a raising BYOK lookup is
caught by the caller's exception guard.

### `managed_compute_decision_for(uid: str) -> Callable[[str], Decision]`

Injected ``decision_for(feature) -> Decision`` for a free-tier policy.

Funding owner is computed inside the closure, not before the policy call.
A raising BYOK/provider lookup therefore becomes the policy's
``policy_unavailable`` (deterministic minimum / suppressed) instead of
crashing the caller. Defined here, next to ``authorize_managed_compute``
and the BYOK lookup it composes, so every producer of the same managed
spend injects the same closure — the coordinator's copy moved here when
the app-integration, X-connector and twitter-persona producers started
consulting the memory-formation policy (flip-review F-3).

## Internal functions

### `_is_free_allowlisted(feature: str) -> bool`

### `_decision(*, allowed: bool, reason: str, feature: str, funding_owner: str, plan: PlanType | None, plan_resolved: bool) -> Decision`

### `_identified_plan(plan: Any) -> PlanType | None`

A known ``PlanType``, or ``None`` when the value cannot be identified.

Unknown strings are not coerced to basic: ``PlanType``'s ``_missing_``
returns ``None`` rather than raising, and a forward-version plan must
take the identification fail-open instead.

### `_resolve_plan(uid: str, subscription: Any) -> tuple[PlanType, bool]`

Return ``(plan, True)``. ``None`` from the lookup is inactive basic.

An unrecognized plan value raises ``_PlanNotIdentified`` so the omi path
can take the bounded identification fail-open rather than pretending the
user is basic.

### `_log_field(value: object, *, default: str) -> str`

One key=value token: no whitespace, so a bad feature name cannot split the line.

### `_emit_managed_compute_decision(decision: Decision) -> None`

One INFO line per terminal decision. A logging fault must not change the answer.

### `_authorize(uid: str | None, feature: str, funding_owner: str, *, subscription: Any, byok_active: Any) -> Decision`

### `_authorize_byok(uid: str, feature: str, *, subscription: Any, byok_active: Any) -> Decision`

### `_plan_if_already_read(subscription: Any) -> tuple[PlanType | None, bool]`

Use a pre-read subscription on the BYOK path; never re-read.

Inactive ``None`` is basic resolved. Unrecognized/malformed plan values
are unresolved ``(None, False)``, never coerced to basic.

### `_authorize_omi(uid: str, feature: str, *, subscription: Any) -> Decision`
