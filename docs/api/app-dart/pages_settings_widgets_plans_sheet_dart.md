# `plans_sheet.dart`

<small>`pages/settings/widgets/plans_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/plans_sheet.dart)</small>

## class `PlansSheet extends StatefulWidget`

Plan picker, upgrade/downgrade and payment management.

Content for a bottom sheet: present it with `showOmiSheet(context: context, padding:
EdgeInsets.zero, builder: (_) => PlansSheet(...))`, which draws the handle, close button and
sheet surface.

## class `_PlansSheetState extends State<PlansSheet>`

### `_initializeStorefront()`

### `setState(()`

### `_loadStorefront()`

### `_storefrontDecision(StorefrontTier tier, StorefrontPrice price)`

### `_selectStorefrontPrice(StorefrontTier tier, StorefrontPrice price)`

### `_loadAvailablePlans()`

### `_handleTrainingDataOptIn()`

### `_handleCancelSubscription()`

### `_getCurrentPlanDetails()`

### `_hasScheduledUpgrade()`

### `_handleSwitchToFreePlan()`

### `_handleDowngradeToFreemium()`

### `_surfacePurchaseError(String message)`

### `_resubscribeCurrent()`

Resubscribe always uses the price already on the subscription. The card
the reader highlighted may be a different interval; that must not become
a silent no-op or a 409.

### `_keepCurrentPriceSelected(List<Map<String, dynamic>> plans)`

### `_selectionMatchesCurrentPrice(UsageProvider provider)`

### `_openPaymentPortal()`

### `initState()`

### `dispose()`

### `_plansOrPlaceholder(UsageProvider usageProvider)`

Plan cards, their loading placeholder, or the failure state with Try Again.

### `build(BuildContext context)`

### `_applySubscriptionCode()`

### `_selectedPriceIsCurrent(Map<String, dynamic>? availablePlans)`

Whether the selected tier and billing period is the price the user already pays (or has
scheduled), so there is nothing to switch to.

### `_tierGrantsDesktop(String tierId)`

Whether a plan tier includes the desktop (macOS) app, per
[PlanType.grantsDesktop]. Returns null for unknown tiers.
