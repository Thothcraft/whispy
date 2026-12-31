# `onboarding_card.dart`

<small>`pages/onboarding/widgets/onboarding_card.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/widgets/onboarding_card.dart)</small>

## class `OnboardingCard extends StatelessWidget`

The black bottom card every first-run step sits in, pinned to the bottom of the step.

[content] scrolls when they do not fit (large text, small phones); [footer] (the step's
buttons) stays visible under them. The card reserves the bottom system inset once, through its
[SafeArea], not twice.

```dart
OnboardingStep(card: OnboardingCard(content: [...], footer: [OmiButton(...)]))
```

### `build(BuildContext context)`

## class `OnboardingStep extends StatelessWidget`

A first-run step: the background shows through above, the [card] sits at the bottom and grows
up to the full height before its content scrolls.

### `build(BuildContext context)`
