# `phone_calls_page.dart`

<small>`pages/phone_calls/phone_calls_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/phone_calls/phone_calls_page.dart)</small>

## class `PhoneCallsPage extends StatefulWidget`

## class `_PhoneCallsPageState extends State<PhoneCallsPage> with SingleTickerProviderStateMixin`

### `initState()`

### `dispose()`

### `_loadContacts()`

### `setState(()`

### `_filterContacts(String query)`

### `build(BuildContext context)`

### `_buildMainPage(BuildContext context)`

### `_buildContactsTab()`

### `_buildKeypadTab()`

### `_buildDialpad()`

### `_sanitizePastedNumber(String input)`

Keep only dialpad-valid characters (digits, *, #) plus a leading +.
Strips spaces, dashes, parens, dots, and other formatting from pasted text
like "+1 (415) 555-1234" → "+14155551234".

### `_showPasteMenu(Offset globalPosition)`

### `_extractCountryCode(String e164Number)`

Extracts the country code (e.g. "+1", "+91") from an E.164 phone number
by matching against known country dial codes (longest match first).

## class `_ContactRow extends StatelessWidget`

### `build(BuildContext context)`

## class `_FreeQuotaBanner extends StatelessWidget`

### `build(BuildContext context)`

## class `_DialpadKey extends StatelessWidget`

### `build(BuildContext context)`
