# `onboarding_card.dart`

<small>`pages/onboarding/variants/yinka/widgets/onboarding_card.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/yinka/widgets/onboarding_card.dart)</small>

## class `OnboardingCard extends StatelessWidget`

The bottom block of a first-run step (title, text, buttons), pinned to the bottom of the step.
No card: it sits straight on the onboarding surface, under the Omi pendant.

[content] scrolls when they do not fit (large text, small phones); [footer] (the step's
buttons) stays visible under them. The card reserves the bottom system inset once, through its
[SafeArea], not twice.

```dart
OnboardingStep(card: OnboardingCard(content: [...], footer: [OmiButton(...)]))
```

### `build(BuildContext context)`

## class `OnboardingStep extends StatelessWidget`

A first-run step: the pendant shows above, the [card] block sits at the bottom and grows
up to the full height before its content scrolls.

### `build(BuildContext context)`

## class `OnboardingHeroStep extends StatelessWidget`

Sign-in and data & privacy: the hero (pendant or film) above, [headline] centred in the space
between it and the buttons, and [buttons] pinned exactly where every other step's Continue sits
(24pt in, 48pt tall, ending [kOnboardingButtonBottomGap] above the safe area) with [legal] in the space below.

### `build(BuildContext context)`

## class `OnboardingHeroButton extends StatelessWidget`

The onboarding action button in the hero steps: the same 48pt pill as the other steps' Continue,
coloured from [OnboardingHero.palette] so it inverts over the film.

### `build(BuildContext context)`
