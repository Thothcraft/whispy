# `notification_channel_strings.dart`

<small>`utils/notification_channel_strings.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/notification_channel_strings.dart)</small>

## class `NotificationChannelStrings`

Localized labels for Android / desktop notification *channels*.

These strings appear in the OS settings UI (Android: Settings → Apps →
Omi → Notifications) and are passed to `awesome_notifications` at
channel-registration time. Because `awesome_notifications` registers
channels eagerly — sometimes before Flutter's widgets binding has a
`BuildContext` available — we cannot use `AppLocalizations` /
`context.l10n` here.

Prefer the in-app locale saved by [LocaleProvider] (`app_locale`), then
fall back to `Platform.localeName`. Call [loadAppLocale] before the first
channel registration so the SharedPreferences read is warm.

### `loadAppLocale()`

Load the in-app locale override. Safe in background isolates.
