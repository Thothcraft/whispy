# `onboarding_step_layout.dart`

<small>`pages/onboarding/variants/yinka/widgets/onboarding_step_layout.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/yinka/widgets/onboarding_step_layout.dart)</small>

## class `OnboardingStepLayout extends StatelessWidget`

The host owns space for navigation above steps that start at the top of the screen.
Bottom-card steps keep their navigation over the background artwork, but their content still
clears it: the step gets a [MediaQuery] whose top padding includes [kOnboardingChromeHeight], so
its own [SafeArea] starts below the navigation while backgrounds bleed to the top edge.

### `build(BuildContext context)`
