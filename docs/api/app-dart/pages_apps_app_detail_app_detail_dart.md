# `app_detail.dart`

<small>`pages/apps/app_detail/app_detail.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/app_detail/app_detail.dart)</small>

## class `AppDetailPage extends StatefulWidget`

## class `_AppDetailPageState extends State<AppDetailPage> with WidgetsBindingObserver, _AppSetupOwner`

### `_launchUrlSafely(Uri uri)`

### `_loadSetupInstructionsMarkdown()`

### `getAppMarkdown(path).then((value)`

### `_tryAutoInstallAfterSetup()`

### `setIsLoading(bool value)`

### `_loadSubscriptionData()`

### `setState(()`

### `_cancelSubscription()`

### `_hasActiveSubscription()`

### `initState()`

### `_openAppHome()`

Opens the app's home page with a launch grant fetched for this open. A grant
is one-use and short-lived, so a catalog copy or an earlier response is never
reused. A failed refresh must not fall back to a consumed grant.

### `_refreshLaunchDetails()`

### `_openSetupStep(int index)`

### `_onExternalIntegrationUpdated()`

### `_applyProviderAppUpdate(App updatedApp)`

### `didChangeDependencies()`

### `dispose()`

### `_stopPaymentCheck()`

### `_checkPaymentStatus(String appId)`

### `build(BuildContext context)`

### `_buildDisabledNotice()`

Shown when the backend has latched `disabled` on the app.

Nothing surfaced this state before, so a disabled app read as healthy here
while every install failed, and the owner had no control that could clear it.

### `_reEnableApp()`

### `_navigateToSetup()`

### `_openSetupInstructions()`

Opens an integration's setup instructions: rendered markdown, an external link, or inline text.

### `_enableApp(String appId)`

### `_enableAppBody(String appId)`

### `_disableApp()`

Disable is immediate with a 5 s Undo (docs/ux-contract.md §4); re-enabling needs no setup.

### `_buildPrimaryAction(AppLocalizations l10n)`

Enable (after the data-access question for external apps), Subscribe, or Disable.

### `_enableWithConsent()`

### `_subscribe()`

### `_confirmCancelSubscription()`

### `_openChatWithApp()`

### `_shareApp(BuildContext buttonContext)`
