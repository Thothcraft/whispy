# `trial_paywall_page.dart`

<small>`pages/paywall/trial_paywall_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/paywall/trial_paywall_page.dart)</small>

## class `TrialPaywallPage extends StatefulWidget`

Variant `trial`: a free-trial paywall shown once right after sign-up. A feature carousel, a
timeline of what happens on which date, the Unlimited feature list, month/year, and a
"Try for a formatted zero amount" button that opens the shared Stripe checkout with a trial. Light canvas on
purpose: it sits between the light onboarding steps. Prices come from the catalog.

## class `_TrialPaywallPageState extends State<TrialPaywallPage>`

### `initState()`

### `dispose()`

### `_dismiss()`

### `_restore()`

### `_checkout(PaywallOffer offer)`

The CTA. A reader back from the yearly checkout without buying is offered monthly, once.

### `_purchase(PaywallOffer offer)`

The selected plan's checkout; null when none opened.

### `_offerMonthly(PaywallOffer offer)`

"Not ready for a year?", once per page. Its button runs the Monthly card's checkout.

### `build(BuildContext context)`

## class `_Header extends StatelessWidget`

### `build(BuildContext context)`

## class `_LegalLinks extends StatelessWidget`

Terms of Use and Privacy Policy beside the trial button (App Store 3.1.2), each a 44pt target.

### `build(BuildContext context)`

## class `_SlideSpec`

## class `_SlideCard extends StatelessWidget`

## class `_SummaryArt extends StatelessWidget`

## class `_ChipArt extends StatelessWidget`

## class `_SpeakersArt extends StatelessWidget`

### `build(BuildContext context)`

## class `_BubbleArt extends StatelessWidget`

### `build(BuildContext context)`

## class `_AppsArt extends StatelessWidget`

### `build(BuildContext context)`

## class `_Dots extends StatelessWidget`

## class `_Card extends StatelessWidget`

## enum `_TimelineEmphasis`

## class `_TimelineRow extends StatelessWidget`

### `build(BuildContext context)`

## class `_FeatureRow extends StatelessWidget`

## class `_PlanCard extends StatelessWidget`

### `build(BuildContext context)`

## class `_Button extends StatelessWidget`

### `build(BuildContext context)`

## class `_MonthlyOffer extends StatelessWidget`

The sheet for a trial-eligible reader who left the yearly checkout, at the monthly catalog price.

### `build(BuildContext context)`

## class `_Skeleton extends StatelessWidget`
