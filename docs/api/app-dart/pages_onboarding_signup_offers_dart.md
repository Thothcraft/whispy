# `signup_offers.dart`

<small>`pages/onboarding/signup_offers.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/signup_offers.dart)</small>

## Functions

### `paywall(String uid, Future<bool?> Function() open)`

Shows the sign-up paywall through [open] unless this account already left it. [open] returns
whether the reader bought, or null when no paywall page was shown (nothing is stored then, so the
next launch decides again exactly as the first did). Returns whether the reader bought.

### `upsell(String uid, Future<bool?> Function() open)`

Shows the downsell through [open] unless this account already left it. [open] returns null when
no sheet was shown (offline, plans not loaded): nothing is stored then.

### `clear(String uid)`
