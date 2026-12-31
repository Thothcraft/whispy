# `contextual_plans.dart`

<small>`pages/settings/widgets/plans/contextual_plans.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/plans/contextual_plans.dart)</small>

## class `_ContextualPlansHost extends StatefulWidget`

## class `_ContextualPlansHostState extends State<_ContextualPlansHost> with TickerProviderStateMixin`

### `dispose()`

## class `BudgetUpsellBanner extends StatefulWidget`

Nonblocking; absent flags/visibility/payload/usage keep the page exactly as before.

## class `_BudgetUpsellBannerState extends State<BudgetUpsellBanner>`

### `didChangeDependencies()`

### `_load(int generation)`

### `build(BuildContext context)`

## class `StorefrontUsageMeter extends StatelessWidget`

Usage-screen meter. The line is the backend string; there is no separate title.

### `build(BuildContext context)`

## class `BudgetUpsellCard extends StatefulWidget`

Pure banner presentation; eligibility is from the backend budget snapshot.

## class `_BudgetUpsellCardState extends State<BudgetUpsellCard>`

### `didUpdateWidget(BudgetUpsellCard oldWidget)`

### `build(BuildContext context)`

## class `McpCapUpsellEntry extends StatefulWidget`

Only the backend's observed daily cap opens this entry, never the key count or tier name.

## class `_McpCapUpsellEntryState extends State<McpCapUpsellEntry>`

### `initState()`

### `_load()`

### `build(BuildContext context)`

## Functions

### `dismiss(String? period)`

### `meterLineForLayout(String line)`

Keeps a CJK segment together so the meter wraps at the `·` separators.
