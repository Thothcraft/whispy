# `goal_text_cleanup.dart`

<small>`pages/onboarding/goal_text_cleanup.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/goal_text_cleanup.dart)</small>

## Functions

### `cleanIntroductionGoal(String transcript)`

Conservative, offline cleanup of a spoken goal. Only anchored speech/prompt
wrappers are removed; the outcome, constraints and negation stay untouched.
