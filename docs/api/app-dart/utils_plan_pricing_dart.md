# `plan_pricing.dart`

<small>`utils/plan_pricing.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/plan_pricing.dart)</small>

## Functions

### `annualDiscountPercent(List<Map<String, dynamic>> plans)`

Whole-percent discount of a tier's annual price vs paying monthly for a year.

Plus/Unlimited bill 9 of 12 months → 25%; legacy Neo → ~17%. Null when the
prices aren't usable or annual isn't cheaper.

### `bestAnnualDiscountPercent(Iterable<List<Map<String, dynamic>>> tiers)`

Largest annual discount across tiers, for the shared yearly-billing toggle.

Tiers discount differently (Neo ~17%, Plus/Unlimited 25%), so the one shared
badge advertises the best available rather than a stale hardcoded number.

### `_annualMonthsFree(List<Map<String, dynamic>> plans)`
