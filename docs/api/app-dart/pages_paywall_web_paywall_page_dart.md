# `web_paywall_page.dart`

<small>`pages/paywall/web_paywall_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/paywall/web_paywall_page.dart)</small>

## class `WebPaywallPage extends StatefulWidget`

Variant `web`: the paywall is a web page, so its layout, copy and order change over the air.
The page only renders; money moves through the same native checkout as every other paywall.

Bridge: the page posts JSON to the `OmiPaywall` channel —
`{"type":"ready"}`, `{"type":"checkout","interval":"year"|"month"}`, `{"type":"free"}`,
`{"type":"restore"}`, `{"type":"fallback"}` — and may define `window.OmiPaywallHost.onCheckout(outcome)`.
The URL carries `source`, `platform`, `locale`, `name`, `free_minutes`, `tier`, and per interval
`<interval>_amount` (minor units) and `<interval>_currency`.

Fail-open: a page that errors, 4xx/5xxs, or never reports ready within [loadTimeout] is replaced
by the native plans sheet, so a dead URL never costs a purchase.

## class `_WebPaywallPageState extends State<WebPaywallPage>`

### `initState()`

### `dispose()`

### `_prepare()`

### `_onMessage(String raw)`

### `_checkout(String interval)`

### `_tell(String method, String argument)`

### `_restore()`

### `_dismiss()`

### `_fallback(PaywallVariantFallbackReason reason)`

Replaces this page with the native plans sheet (control) and records why.

### `build(BuildContext context)`
