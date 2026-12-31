# `plan_storefront.dart`

<small>`models/plan_storefront.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/models/plan_storefront.dart)</small>

## class `PlanStorefront`

Presentation only. The backend owns tier rank, recommendation, copy, prices and entitlements.
Schema version 2 is the only accepted payload. Unknown versions and malformed purchasable prices fail closed.

## enum `StorefrontCheckoutDecision`

Checkout, resubscribe the current price, or refuse.

## class `StorefrontTier`

### `priceFor(String interval)`

## class `StorefrontPrice`

## class `StorefrontCurrentPlan`

## class `StorefrontUsage`

## class `ChatAtCap`

Backend-owned composer state. Never inferred from a local tier or message count.

## Functions

### `_storefrontLadderRank(String? id)`

basic < plus < operator < architect < unlimited_v2 (Omi Pro, the only plan
sold). Null when [id] is not on that ladder.

### `_isOffLadderOrUnknown(String? id)`

### `_higherRank(int? left, int? right)`

### `_priceOnTier(StorefrontTier tier, String? id)`

### `_object(Object? value)`

### `_text(Map<String, dynamic> json, String key)`

### `_optionalCount(Map<String, dynamic> json, String key)`

### `_optionalText(Map<String, dynamic> json, String key)`

### `_boolean(Map<String, dynamic> json, String key)`
