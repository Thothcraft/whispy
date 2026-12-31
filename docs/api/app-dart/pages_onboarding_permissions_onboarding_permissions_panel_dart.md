# `onboarding_permissions_panel.dart`

<small>`pages/onboarding/permissions/onboarding_permissions_panel.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/permissions/onboarding_permissions_panel.dart)</small>

## enum `OnboardingPermission`

The permissions the first-run flow and the returning-user interstitial ask for.

"Always" location is deliberately not here: it is asked by the feature that needs it
(Settings → Permissions), never during first run (docs/ux-contract.md §15).

[bluetooth] is asked as the app opens; the first-run step shows it again only when it was not
allowed. The returning-user interstitial does not list it.

## class `OnboardingPermissionsSource`

Reads and requests [OnboardingPermission]s. The default reads the platform directly and requests
through [OnboardingProvider] (which keeps its telemetry and flags); tests pass a fake.

## class `PlatformOnboardingPermissionsSource implements OnboardingPermissionsSource`

### `status(OnboardingPermission permission)`

### `request(OnboardingPermission permission)`

## class `OnboardingPermissionsPanel extends StatefulWidget`

The permission rows shared by the onboarding step and the interstitial: one
[OmiPermissionRow] per permission, each with its own Allow / Open Settings.

A row's Allow asks for that permission alone; the screens' Continue asks for whatever is still
missing ([requestMissingOnboardingPermissions]). States are re-read when the app returns to the
foreground, so a permission switched on in Settings shows as allowed.

## class `_OnboardingPermissionsPanelState extends State<OnboardingPermissionsPanel> with WidgetsBindingObserver`

### `initState()`

### `dispose()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_refresh()`

### `_allow(OnboardingPermission permission)`

### `build(BuildContext context)`

## Functions

### `onboardingPermissionIcon(OnboardingPermission permission) => switch (permission)`

The same glyphs as the Settings permission list.

### `onboardingPermissionTitle(AppLocalizations l10n, OnboardingPermission permission) => switch (permission)`

### `onboardingPermissionReason(AppLocalizations l10n, OnboardingPermission permission) => switch (permission)`

### `requestMissingOnboardingPermissions(OnboardingPermissionsSource source)`

What Continue does on the first-run step and the interstitial: asks, in row order, for every
permission that can still be asked. Allowed, blocked and service-off ones are left alone, and a
failed ask never keeps the reader on the screen.
