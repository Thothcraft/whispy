# `pocket_pairing_step.dart`

<small>`pages/onboarding/variants/pocket/pocket_pairing_step.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/pocket/pocket_pairing_step.dart)</small>

## class `PocketPairingStep extends StatefulWidget`

Pairing with no "do you have an Omi" question. The body is Home's Connect page itself
([ConnectDevicePage]): the same scan, nearby device list, tap-to-connect path and help, plus
"Not now". Back or Not now leaves the step.

## class `_PocketPairingStepState extends State<PocketPairingStep>`

### `initState()`

### `_maybeAdvanceOnReconnect()`

The pendant already connected, or a saved one reconnecting on its own while the step is open,
completes pairing once. A tap-to-connect still connecting or settling is left to
[OnboardingProvider.handleTap], which calls goNext itself after its settle and persistence. A
tap that finished after the reader left (Not now) advances here when they come back.

### `dispose()`

### `_finish(bool connected)`

### `_back()`

Back (button, system back or the iOS swipe) leaves as skipped; mid-connect it never claims a
connection or opens the walkthrough.

### `build(BuildContext context)`

### `_scaffold(BuildContext context)`
