# `setup_page.dart`

<small>`pages/onboarding/setup_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/setup_page.dart)</small>

## class `OnboardingSetupPage extends StatefulWidget`

"Setting up your Omi": the last moment before the completion screen. A short checklist ticks
through the personalization steps while any setup the flow started earlier ([pendingWork])
finishes, then the page advances itself through [onFinished].

[ratingPromptDelay] after the page appears, a native-style alert asks whether Omi has been nice
to use; "Yes" opens the platform's in-app review sheet ([requestReview]), "Not really" just
closes. The page never advances while that alert is open.

Shown only behind [OnboardingSetupRatingPromptGate]; the wrapper owns that decision.

## class `_OnboardingSetupPageState extends State<OnboardingSetupPage> with SingleTickerProviderStateMixin`

### `initState()`

### `dispose()`

### `_tick(int completed)`

### `_finishWhenReady()`

### `_showRatingPrompt()`

### `build(BuildContext context)`

## enum `_StepState`

## class `_SetupStepRow extends StatelessWidget`

### `build(BuildContext context)`
