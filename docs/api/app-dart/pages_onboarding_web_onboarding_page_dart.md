# `web_onboarding_page.dart`

<small>`pages/onboarding/web_onboarding_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/web_onboarding_page.dart)</small>

## enum `WebOnboardingResult`

What the web onboarding page asked for when it closed.

## class `WebOnboardingPage extends StatefulWidget`

First-run onboarding rendered from a web page (flag `onboarding-webview`), so the steps, copy
and order change over the air. The page runs after sign-in and consent; the native wrapper still
owns completion (server sync, preferences, home routing).

Bridge: the page posts JSON to the `OmiOnboarding` channel —
`{"type":"ready"}`, `{"type":"set_name","name":"…"}`,
`{"type":"permission","kind":"notifications"|"location"|"background"}`,
`{"type":"complete"}`, `{"type":"fallback"}` — and may define
`window.OmiOnboardingHost.onPermission(kind, status)` to receive results.

Fail-open: a page that errors or never reports ready within [loadTimeout] returns
[WebOnboardingResult.fallback] and the native steps run exactly as before.

## class `_WebOnboardingPageState extends State<WebOnboardingPage>`

### `initState()`

### `dispose()`

### `_prepare()`

### `_onMessage(String raw)`

### `_permission(Object? kind)`

### `_close(WebOnboardingResult result)`

### `_fallback(OnboardingWebviewFallbackReason reason)`

### `build(BuildContext context)`
