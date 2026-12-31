# `utils.storefront`

<small>`utils/storefront.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/storefront.py)</small>

Backend-only presentation policy. Does not grant entitlements or mutate billing.

**`RANK`** = `{'basic': 0, 'plus': 1, 'operator': 2, 'architect': 3}`

**`UNRANKED_HIGHER`** = `{'operator', 'architect'}`


## Functions

### `load_ladder() -> dict[str, Any]`

`@lru_cache(maxsize=1)`

### `is_legacy_plan(plan: str, price_id: str | None, bindings: set[str]) -> bool`

### `cancel_resubscribe_only(*, current_plan: str, legacy: bool, cancel: bool) -> bool`

Paid non-legacy cancellation: the payment API rejects every price except resubscribe.

### `tier_action(*, current_plan: str, tier_plan: str, legacy: bool, cancel: bool) -> Literal['checkout', 'current', 'none']`

checkout, current, or none. Legacy never checks out. Cancel offers Resubscribe on the current tier only.

### `is_higher_offer(current_plan: str, tier_plan: str) -> bool`

### `is_budget_cap_surface(*, trigger: str | None, percent: float | int | None) -> bool`

Exhausted monthly budget. ``usage_budget`` below 100 is the 80% surface.

Header copy already splits that one trigger: percent >= 100 is
``budget_100``, otherwise ``budget_80``. There is no second trigger.
Other triggers, including settings (no trigger), are not budget surfaces.

### `include_architect_card(*, current_plan: str, resubscribe_only: bool, trigger: str | None, percent: float | int | None) -> bool`

Pro omits Architect except when the monthly budget is exhausted.

Cancel-scheduled Pro still lists Architect, blocked, because that sheet
shows every ladder tier and the only purchase is Resubscribe.

### `recommended_plan_id(current_plan: str, trigger: str | None, *, budget_cap: bool = False, legacy: bool = False) -> str | None`

Badge only. A badge is not a selection.

Pro is badged Architect only on the exhausted surface, and only when that
card can check out. Legacy Pro never checks out, so it is not badged.

### `offered_intervals(*, current_plan: str, tier_plan: str, current_interval: str | None, available: list[str], resubscribe_only: bool = False, legacy: bool = False) -> list[str]`

Same tier: annual → monthly is never offered.

Monthly → annual is allowed, and that yearly price is the only one on the
switch card. Resubscribe offers only the current interval. When the current
price cannot be retrieved, the paid current card offers no interval, so a
yearly subscriber is not shown the monthly price.

### `build_storefront(*, catalog_revision: int, ladder: dict[str, Any], bindings: list[str], recognized: list[dict[str, Any]], subscription: Subscription, retrieve_price: Callable[[str], dict[str, Any]], purchasable: Callable[[str], bool], usage: StorefrontUsage, source: str | None = None, trigger: str | None = None, locale: str | None = None) -> StorefrontResponse`

### `build_single_plan_storefront(*, catalog_revision: int, subscription: Subscription, usage: StorefrontUsage, retrieve_price: Callable[[str], dict[str, Any]], trigger: str | None = None, locale: str | None = None) -> StorefrontResponse`

Omi Pro (`unlimited_v2`) offer sheet for a buyer with no current paid plan.

Omi Pro is the only plan sold, on every platform. The ladder sheet has no
Omi Pro card, so this single-tier v2 sheet is served instead; current
subscribers keep the ladder sheet via `build_storefront`.

## Internal functions

### `_valid_price_rows(rows: list[dict[str, Any]], *, current: bool = False) -> list[dict[str, Any]]`

### `_prices_for(rows: list[dict[str, Any]], *, offered: list[str], locale: str | None, current: bool = False, switch_yearly: bool = False) -> list[StorefrontPrice]`

### `_compact(*, is_current: bool, action: str, prices: list[StorefrontPrice]) -> bool`

Current card with no purchase button. Current cards already send no bullets.

### `_free_price(currency: str, locale: str | None) -> StorefrontPrice`

### `_retrieve(retrieve_price: Callable[[str], dict[str, Any]], price_id: str | None) -> dict[str, Any] | None`

### `_mcp_cap(ladder: dict[str, Any], plan_id: str) -> int | None`

### `_sheet_months_free(tiers: list[StorefrontTier]) -> int | None`

### `_configured_unlimited_v2_rows(retrieve_price: Callable[[str], dict[str, Any]]) -> list[dict[str, Any]]`

Live Stripe rows for the configured Omi Pro (`unlimited_v2`) prices.

Mirrors `_configured_plan_price_id(PRIMARY_BILLING_ENV_VARS[unlimited_v2])`
in utils.subscription without importing it (that would cycle). A missing
env price or a failed retrieval just drops that interval.
