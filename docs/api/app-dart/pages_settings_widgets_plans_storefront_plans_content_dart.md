# `storefront_plans_content.dart`

<small>`pages/settings/widgets/plans/storefront_plans_content.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/plans/storefront_plans_content.dart)</small>

## class `StorefrontPlansContent extends StatefulWidget`

Pure presentation. Rank, recommendation, prices, copy, and eligibility arrive from the server.
The host retains purchase and payment-management calls and the close shell.

## class `_StorefrontPlansContentState extends State<StorefrontPlansContent>`

### `_applyInitialInterval(PlanStorefront data)`

### `build(BuildContext context)`

### `_plans(PlanStorefront data)`

### `_offeredPrice(StorefrontTier tier, String interval)`

Selected interval when that price exists. A card with one price shows it on
either chip, so a yearly switch stays visible while other tiers stay monthly.

### `_tierCard(StorefrontTier tier, PlanStorefront storefront, String interval)`

### `_orderedTiers(List<StorefrontTier> tiers, bool cancelScheduled)`

### `_badge(String label)`
