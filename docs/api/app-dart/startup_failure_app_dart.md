# `startup_failure_app.dart`

<small>`startup_failure_app.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/startup_failure_app.dart)</small>

## class `StartupConfigurationError implements Exception`

A startup check rejected how this build is configured (environment profile, API endpoint).
Retrying cannot fix it, so the failure screen offers support instead of Try Again.

## class `StartupFailureApp extends StatelessWidget`

Shown when `_init()` throws before the app's first frame.

The raw error sits behind a collapsed "Details" disclosure (open by default for a configuration
error, whose message points at it).

Deliberately self-contained: no providers, no services and no theme lookups. Everything it could
depend on is exactly what may have just failed to initialise, so it renders from Flutter, the
design tokens (plain constants), the stateless [OmiSpinner] and the generated strings, looked up
for the device locale without a localisation scope (English when the locale is not supported).

Without this the app sits on the launch storyboard indefinitely — `runApp()`
never runs, and `debugPrint` from the zone handler is invisible in profile
and release builds. A startup guard rejecting a misconfigured
`OMI_API_BASE_URL` is a precise, actionable error; presenting it as a blank
splash screen is what made it expensive to diagnose.

The wording follows the error class: a [StartupConfigurationError] says the build is at fault and
offers Contact Support; anything else offers Try Again ([onRetry], which re-runs start-up) and
Contact Support.

### `_strings()`

### `build(BuildContext context)`

## class `_ErrorDetails extends StatefulWidget`

The raw error, collapsed under "Details" until someone (usually support) asks for it. Selectable
so it can be copied off a device with no debugger attached, which is the situation this screen
exists for.

## class `_ErrorDetailsState extends State<_ErrorDetails>`

### `build(BuildContext context)`

## class `_RetryButton extends StatefulWidget`

Try Again with a busy state, so a second tap cannot start two start-ups.

## class `_RetryButtonState extends State<_RetryButton>`

### `_retry()`

### `build(BuildContext context)`
