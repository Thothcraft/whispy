# `episode_presentation.dart`

<small>`pages/episodes/episode_presentation.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/episode_presentation.dart)</small>

## Functions

### `runningLength(Duration elapsed, AppLocalizations l10n)`

The shared localized live length keeps seconds as the episode grows.

### `topics(Episode? episode)`

The last two moment headings, newest last: "lunch plans, git support for agents".

### `streamingSource(CaptureProvider provider)`

The source capturing right now, or null when nothing is streaming live (Transcribe Later,
a dropped pendant and a call keep their own Home card).

### `displayState(CaptureProvider provider)`

The capture's state, resolved exactly as the Home capture card and the live page resolve it.

### `coversLabel(Episode episode, DateTime now, AppLocalizations l10n, OmiDateFormat dates)`

How far the running notes reach, "Covers up to 9:28 AM · full notes when it wraps up".
Notes with no moment behind them yet say when they last changed instead.

### `updatedLabel(Episode episode, DateTime now, AppLocalizations l10n)`
