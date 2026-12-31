# `page.dart`

<small>`pages/home/page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/page.dart)</small>

## class `HomePageWrapper extends StatefulWidget`

## class `_HomePageWrapperState extends State<HomePageWrapper>`

### `build(BuildContext context)`

## class `_HomePageProduct extends StatefulWidget`

## class `_HomePageProductState extends State<_HomePageProduct>`

### `_showHomeTrialSheetOnce()`

Pocket's placement: the trial paywall once more, on the first tap in Home, for a reader who
declined both sign-up offers. Fires at most once per device; a paid or ineligible reader
never sees it.

### `initState()`

### `build(BuildContext context)`

## class `HomePage extends StatefulWidget`

## class `_HomePageState extends State<HomePage> with WidgetsBindingObserver, TickerProviderStateMixin`

### `_ensurePageInitialized(int pageIndex)`

### `_schedulePageInitialization(int pageIndex)`

### `_buildPages(int selectedIndex)`

### `_scrollToTop(int pageIndex)`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `AppleRemindersSyncService().syncOnForegroundResume().then((_)`

### `_onReceiveTaskData(dynamic data)`

### `_showNewest() => WidgetsBinding.instance.addPostFrameCallback((_)`

### `initState()`

### `unawaited(localRecordings.refresh().then((_)`

### `_openSettings()`

Opens Settings, and once the reader is back on Home restarts capture if they changed the
language, speech profile or transcription model (onboarding-home #25: compare after the sheet
closes, not the moment it opens).

### `_checkForAnnouncements()`

Startup prompts (changelog, announcements, device tutorial, firmware notices) go through
[PromptQueue]: one at a time, never while recording, on a call or during a firmware update.

### `_checkDeviceOnboarding(BtDevice device)`

### `_registerAutoSyncCallback()`

### `_startHomeWidgets()`

### `_scheduleHomeWidgetFreshness(ActionItemsProvider tasks)`

### `_initQuickActions()`

### `_onDeviceStateChangedForQuickActions()`

### `_onDeviceConnectedForAnnouncements(BtDevice device)`

### `_listenToFreemiumThreshold()`

### `updateEntitlement()`

### `_onCaptureProviderChanged()`

### `_listenToMessagesFromNotification()`

### `build(BuildContext context)`

### `_buildChatBar(BuildContext context)`

### `_buildTasksActions(BuildContext context)`

Export and the completed toggle, beside the switcher while Tasks is showing.

### `_openCalendar(BuildContext context)`

### `_buildAppBar(BuildContext context, bool onHome)`

### `dispose()`

## class `_TabLoadingSkeleton extends StatelessWidget`

### `build(BuildContext context)`
