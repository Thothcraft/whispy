# `billing_price.dart`

<small>`utils/billing_price.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/billing_price.dart)</small>

## Functions

### `formatBillingPrice(int amountMinor, String currency)`

Purchase amounts use the catalog's currency and Stripe minor units. Keep the
currency unambiguous and the number stable across device/app locales, just
like the fixed-currency checkout. Language around the amount is localized.
