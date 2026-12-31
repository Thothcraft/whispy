# `sync_step_bar.dart`

<small>`pages/conversations/widgets/sync_step_bar.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/sync_step_bar.dart)</small>

## class `SyncStepBar extends StatelessWidget`

One determinate bar for the whole sync: Omi → phone, upload, transcribe.

Each finished step counts as a third and the active step adds its [fraction], so the bar only
ever fills left to right across the sync. A null [fraction] means the active step has started
but has no measurable amount yet; the bar then holds at the start of that step.

### `build(BuildContext context)`
