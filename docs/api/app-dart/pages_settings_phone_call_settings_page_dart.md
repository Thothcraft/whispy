# `phone_call_settings_page.dart`

<small>`pages/settings/phone_call_settings_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/phone_call_settings_page.dart)</small>

## class `PhoneCallSettingsPage extends StatefulWidget`

The user's verified caller-ID numbers, with delete.

Safe to open from anywhere (Settings, the Phone page): it reloads the numbers on open, shows a
spinner until they arrive, and with no verified number offers the setup flow.

## class `_PhoneCallSettingsPageState extends State<PhoneCallSettingsPage>`

### `initState()`

### `build(BuildContext context)`

### `_confirmDelete(BuildContext context, PhoneCallProvider provider, String id, String phoneNumber)`

### `_retryDelete(PhoneCallProvider provider, String id)`

### `_formatVerifiedAt(BuildContext context, String verifiedAt)`
