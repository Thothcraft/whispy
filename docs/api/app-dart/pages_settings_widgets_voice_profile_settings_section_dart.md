# `voice_profile_settings_section.dart`

<small>`pages/settings/widgets/voice_profile_settings_section.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/voice_profile_settings_section.dart)</small>

## class `VoiceProfileSettingsSection extends StatefulWidget`

Two switches that control voice learning: whether Omi asks the user to tag
voices, and whether naming someone saves a short voice sample of them.

## class `_VoiceProfileSettingsSectionState extends State<VoiceProfileSettingsSection>`

### `initState()`

### `build(BuildContext context)`

## Functions

### `_liveCaptureProvider(BuildContext context)`

The app-wide capture provider when one is reachable from this context, for
forwarding Settings-side voice restorations to a live capture. The provider
lives above the app shell, so in practice this only misses in isolated
widget tests — restoring then simply skips the capture-side retirement.
