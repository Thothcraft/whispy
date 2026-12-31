# `permissions_widget.dart`

<small>`pages/onboarding/variants/yinka/permissions_widget.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/yinka/permissions_widget.dart)</small>

## enum `OnboardingPermissionCardState`

How one card on the first-run permissions step looks.

## class `PermissionsWidget extends StatefulWidget`

First-run permissions step: one switch card per permission (docs/ux-contract.md §15).

Each card is answered by toggling it, which shows that permission's system prompt. A "no" is an
answer: the card turns orange (notifications: red with "Tap to fix") and the reader can still
continue. Continue unlocks once every card has been answered. Bluetooth is asked as the app
opens, so its card only appears when it was not allowed.

## class `_PermissionsWidgetState extends State<PermissionsWidget> with WidgetsBindingObserver`

### `initState()`

### `dispose()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_read(OnboardingPermission permission)`

### `_load()`

### `setState(()`

### `_refresh()`

### `_stateOf(OnboardingPermission permission)`

### `_onTap(OnboardingPermission permission)`

### `build(BuildContext context)`

## class `_OnboardingPermissionRow extends StatelessWidget`

One permission as its own card: icon tile, title, and the switch. A line under the title
appears only when there is something to do (Bluetooth off, notifications to fix).

### `build(BuildContext context)`
