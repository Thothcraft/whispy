# `referral_page.dart`

<small>`pages/referral/referral_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/referral/referral_page.dart)</small>

## class `ReferralLinkSession`

A request owns its authenticated session until the link is used, not just
until the HTTP response arrives. No referral URL is persisted.

## class `ReferralPage extends StatefulWidget`

## class `_ReferralPageState extends State<ReferralPage> with WidgetsBindingObserver`

### `initState()`

### `_accountChanged()`

### `setState(()`

### `scheduleMicrotask(()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_load()`

### `_claim()`

### `_qrCard() => Builder(builder: (anchor)`

### `dispose()`

### `build(BuildContext context)`

## class `_DashedCircle extends CustomPainter`

### `paint(Canvas canvas, Size size)`

## Functions

### `_authenticatedSession()`

### `referralShortLink(String url)`

Host + path with the signed token shortened; copy and share always use the full link.
