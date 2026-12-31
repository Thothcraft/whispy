# `settings_groups.dart`

<small>`pages/settings/settings_groups.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/settings_groups.dart)</small>

## class `SettingsTag extends StatelessWidget`

The Settings group pages. The Settings sheet shows Account, the five groups here, Integrations
and Developer Settings; each group row opens one of these pages, which lists the rows that used
to sit at the top level (or on Profile) with their behaviour unchanged.

Every page is opened through [openSettingsDestination], which records "Settings Page Opened"
with the group's page name.
A small coloured label after a row title ("BETA", "NEW").

### `build(BuildContext context)`

## class `_GroupPage extends StatelessWidget`

The shared page shell: back button, title, and grouped rows on the page colour.

### `build(BuildContext context)`

## mixin `_GroupRows <T extends StatefulWidget> on State<T>`

Opening a row from a group page, then redrawing it: row values (transcription provider, voice
response) may have changed on the page just closed.

### `open(SettingsDestination destination)`

## class `DeviceGroupPage extends StatefulWidget`

Device: the device's settings, Offline Sync and Phone Calls.

## class `_DeviceGroupPageState extends State<DeviceGroupPage> with _GroupRows`

### `build(BuildContext context)`

## class `RecordingGroupPage extends StatefulWidget`

Recording & Transcription: how Omi hears you (provider, language, vocabulary), your voice and
the people around you, when conversations end, and the two capture modes.

## class `_RecordingGroupPageState extends State<RecordingGroupPage> with _GroupRows`

### `_transcriptionValue()`

### `_voiceResponseModeLabel(int mode)`

### `_setBackgroundMode(bool value)`

### `_setTranscribeLater(bool value)`

### `setState(()`

### `build(BuildContext context)`

## class `NotificationsDisplayGroupPage extends StatefulWidget`

Notifications & Display: notifications, the home screen and how conversations are listed.

## class `_NotificationsDisplayGroupPageState extends State<NotificationsDisplayGroupPage> with _GroupRows`

### `_appearanceLabel(ThemeMode mode) => switch (mode)`

### `_showAppearancePicker()`

### `build(BuildContext context)`

## class `PrivacyDataGroupPage extends StatefulWidget`

Privacy & Data: data protection, and exporting or importing data.

## class `_PrivacyDataGroupPageState extends State<PrivacyDataGroupPage> with _GroupRows`

### `build(BuildContext context)`

## class `HelpAboutGroupPage extends StatefulWidget`

Help & About: the help center (where Intercom is supported), What's New, and the
app version with a copy button.

## class `_HelpAboutGroupPageState extends State<HelpAboutGroupPage> with _GroupRows`

### `initState()`

### `_getShortDeviceInfo()`

### `_loadAppAndDeviceInfo()`

### `setState(()`

### `_copyVersionInfo()`

### `_buildVersionInfo()`

### `build(BuildContext context)`
