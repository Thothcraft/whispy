# `onboarding_plain_step.dart`

<small>`pages/onboarding/variants/yinka/widgets/onboarding_plain_step.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/yinka/widgets/onboarding_plain_step.dart)</small>

## class `OnboardingPlainStep extends StatelessWidget`

A first-run step without artwork: the title (and an optional line under it) at the top, the
step's [body] below, and the step's [action] pinned to the bottom, above the keyboard when it is
up. The host's [MediaQuery] top padding already clears the progress line and back button.

With [centered], the title stays at the top and the body sits in the middle of the space between
the title and the action, staying centred as the keyboard opens and closes.

### `build(BuildContext context)`

## class `OnboardingPermissionToggle extends StatelessWidget`

The toggle on a first-run permission row. The state's colour lives only inside the switch:
grey track when unanswered, the accent when allowed, orange (or [deniedColor]) when the reader
said no, with a "!" on the thumb so the state does not rely on colour alone.

### `build(BuildContext context)`
