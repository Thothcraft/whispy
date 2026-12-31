# `recording_list_item.dart`

<small>`pages/conversations/widgets/recording_list_item.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/recording_list_item.dart)</small>

## class `RecordingListItem extends StatelessWidget`

A row in the conversations list for a batch/offline-mode recording captured
locally. Unlike a conversation it has no title/icon yet — it shows the
recording's time + duration, its state, and an inline play/pause button that
decodes and plays the local audio on device. Tapping opens a floating
playback sheet (transcribe, share, delete).

### `build(BuildContext context)`

## class `_OnDeviceStatus extends StatelessWidget`

A pending recording's on-device status (setup, transcribing, waiting to transcribe) while the
on-device flag is on; otherwise [fallback], the row's usual status line. A charger wait is not
shown here: Offline Sync names it.

### `build(BuildContext context)`
