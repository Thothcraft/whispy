# `usage_page.dart`

<small>`pages/settings/usage_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/usage_page.dart)</small>

## class `UsagePage extends StatefulWidget`

## class `_UsagePageState extends State<UsagePage> with TickerProviderStateMixin, WidgetsBindingObserver`

### `_loadFairUseStatus()`

### `_loadAvailablePlans()`

### `_shareUsage()`

### `_getPeriodForIndex(int index)`

### `_handleTabSelection()`

### `_fetchPeriodIfNeeded(String period)`

### `_hasCachedUsage(UsageProvider provider, String period) => switch (period)`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_refreshActivePeriodOnResume()`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

### `_buildSubscriptionInfo(BuildContext context, UsageProvider provider)`

### `_buildFairUseBanner()`

### `_buildEmptyState()`

### `onRefresh()`

### `_buildAllowanceMeters(UserSubscriptionResponse? subscription)`

### `_buildChatQuotaLine(BuildContext context, UsageProvider provider)`

## class `_UsageMeter extends StatelessWidget`

"12 of 30 min used this month" with a progress bar, and an optional hint under it.

### `build(BuildContext context)`

## class `_OnDeviceHint extends StatelessWidget`

A sentence with an underlined link to on-device transcription settings.

### `build(BuildContext context)`
