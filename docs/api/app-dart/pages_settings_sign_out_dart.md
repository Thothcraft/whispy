# `sign_out.dart`

<small>`pages/settings/sign_out.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/sign_out.dart)</small>

## Functions

### `clearPreferencesForSignOut()`

Clears the preferences store except [kPreferencesKeptOnSignOut] (see there).

### `confirmAndSignOut(BuildContext context)`

Asks "Sign Out?" (destructive, confirmed every time) and, on confirm, signs out and returns to
the auth screen. The message says what happens: sign in again; the paired device and app
preferences stay on the phone.
