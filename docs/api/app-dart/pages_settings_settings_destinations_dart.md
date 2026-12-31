# `settings_destinations.dart`

<small>`pages/settings/settings_destinations.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/settings_destinations.dart)</small>

## Functions

### `openSettingsDestination(BuildContext context, SettingsDestination destination)`

Opens [destination] from Settings (a row or a search result).

Pages are pushed with the platform route (iOS back swipe intact); actions (export, timeout
picker, sign out, What's New) run in place. The switch is exhaustive: every
[SettingsDestination] has exactly one way to open it.

### `openConnectAgent(BuildContext context)`

Connect an Agent: ChatGPT in one tap, and agents with their own computer through a prompt that
carries a one-time key link.

### `openVoiceProfile(BuildContext context)`

The one voice-profile flow: the guided introduction (#14514), where sentence starters become
the voice sample, memories and a goal. Every entry point opens it, with or without an existing
voice profile; the older question-based redo page is no longer reachable (see the PR notes).

### `helpCenterUrl(Locale locale)`

### `_openHelpCenter(BuildContext context)`
