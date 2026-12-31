# `outline_paywall_page.dart`

<small>`pages/paywall/outline_paywall_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/paywall/outline_paywall_page.dart)</small>

## class `OutlinePaywallPage extends StatefulWidget`

Variant `outline`: the soft paywall from PR #21412 (Graphite direction), on the app's real plan
catalog and the shared checkout. Black canvas, white accent, and "Use Free Plan" always visible,
so nobody is blocked. Prices come from the catalog; nothing here is hardcoded.

## class `_OutlinePaywallPageState extends State<OutlinePaywallPage> with TickerProviderStateMixin`

### `initState()`

### `_dismiss()`

### `_restore()`

### `_purchase(PaywallOffer offer)`

### `_openPlans()`

### `build(BuildContext context)`

## enum `_ButtonKind`

## class `_Button extends StatelessWidget`

### `build(BuildContext context)`

## class `_PlanOption extends StatelessWidget`

### `build(BuildContext context)`

## class `_Skeleton extends StatelessWidget`
