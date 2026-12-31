# `session_replay.dart`

<small>`utils/analytics/session_replay.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/session_replay.dart)</small>

## class `SessionReplay`

PostHog mobile session replay, off unless the `mobile-session-replay` flag turns it on.

Setup never records: `PostHogConfig.sessionReplay` stays false because project 302298 has
"Record user sessions" on, so that switch would record every user from launch. Recording starts
through the SDK's start API once the flag resolves true for the settled analytics identity, and
stops when product analytics is turned off, the identity changes, the app leaves the foreground,
or the server hides subscription UI (App Review, also BYOK and reviewer accounts). Frames are not
masked: a recording shows the screen as the user sees it.

### `configure(PostHogConfig config)`

Replay settings for `Posthog().setup`. The SDK masks every text and image by default; replay
here records the screen unmasked.

### `attach()`

Starts following consent and identity; idempotent.

### `detach()`

### `appReview(bool? value)`

The server's App Review answer (subscription UI hidden), or null until the subscription loads.

### `foreground(bool value)`

Capture runs only in the foreground: in the background the SDK's ticker would keep queueing a
frame callback every tick with no frame to run it.

### `_onIdentity()`

### `_resolveFlag(int generation)`

### `_apply()`

### `_startRecording()`

### `_stopRecording()`

### `unawaited(_stop().catchError((Object _)`

## class `SessionReplayScope extends StatefulWidget`

Puts PostHog's replay root over the app and tells [SessionReplay] about App Review and the
app's lifecycle. A passthrough where replay cannot run (no PostHog key, not iOS/Android).

## class `_SessionReplayScopeState extends State<SessionReplayScope> with WidgetsBindingObserver`

### `initState()`

### `didChangeDependencies()`

### `_onUsage()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `dispose()`
