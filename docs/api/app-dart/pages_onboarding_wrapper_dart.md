# `wrapper.dart`

<small>`pages/onboarding/wrapper.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/wrapper.dart)</small>

## class `OnboardingWrapper extends StatefulWidget`

## class `_OnboardingWrapperState extends State<OnboardingWrapper> with TickerProviderStateMixin`

### `_getVoiceController()`

### `initState()`

### `setState(()`

### `dispose()`

### `_completeOnboardingTelemetry()`

### `_routeWithPermissionsCheck(BuildContext context)`

### `_maybeShowOnboardingPaywall()`

The experiment's end-of-onboarding placement: only arms whose payload asks for it, never
control, and never when subscription UI is hidden (the router checks that). The `trial` arm
has its placement right after sign-up instead ([_maybeShowSignupPaywall]).

### `_maybeShowSignupPaywall()`

### `_enterSteps()`

Enters the steps after sign-in and consent: Pocket's flow. The other arms are debug-only: Reid's
web page, Yinka's flow, or the native step the reader left off at. A web page that falls back
lands on that same native step.

### `_goNext()`

### `_leaveKnowledgeGraph()`

### `_ensureSetupPageFlag()`

Setup page when the flag allows it, otherwise the completion screen. Used by the Knowledge
Graph step's Continue and, while that step is hidden, straight from the speech profile.

### `_continueAfterKnowledgeGraph()`

### `_leaveSpeechProfile()`

### `_rememberStep(int index)`

### `_resumeStep()`

The step to reopen after the app was killed mid-onboarding: the last step the reader reached,
or Name.

### `resolveResumeStep(int saved)`

### `_goBack()`

Back — the on-screen control, Android system back and the iOS swipe all land here.

### `_useDifferentAccount()`

"Use a Different Account" on the consent step: sign out and start again from the beginning.

### `_updateBackgroundImage(int pageIndex)`

### `_precacheNextImage(int currentIndex)`

### `_getBackgroundImageForIndex(int pageIndex)`

### `_background()`

### `build(BuildContext context)`

## class `OnboardingProgressDots extends StatelessWidget`

The first-run progress: one dot per real step, the current one larger, with a spoken
"Step N of M".

### `build(BuildContext context)`
