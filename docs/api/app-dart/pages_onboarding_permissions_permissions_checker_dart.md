# `permissions_checker.dart`

<small>`pages/onboarding/permissions/permissions_checker.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/permissions/permissions_checker.dart)</small>

## class `PermissionsInterstitialPage extends StatefulWidget`

Interstitial shown when onboarding was completed (from backend) but permissions haven't been
granted on this device (fresh install). Same rows as the first-run step
([OnboardingPermissionsPanel]); Continue asks for whatever is still missing, then goes home.

## class `_PermissionsInterstitialPageState extends State<PermissionsInterstitialPage>`

### `initState()`

### `_goHome(BuildContext context)`

### `build(BuildContext context)`

## Functions

### `arePermissionsGranted()`

Checks if critical permissions are granted. Returns true if all are granted.

The microphone is not part of this gate on purpose: it is asked when the reader first records
(docs/ux-contract.md §15), so a returning user is not held here for it.
