# `sync_confirmation.dart`

<small>`utils/sync_confirmation.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/sync_confirmation.dart)</small>

## Functions

### `confirmSyncForCustomStt(BuildContext context)`

Confirmation gate for manually syncing offline recordings.

Users on a third-party (custom) STT provider transcribe live on their own
provider, so their recordings normally never touch Omi's STT. Offline files,
however, can only be processed on Omi's servers — which means they DO use
Omi transcription and count toward the plan limit. Auto-sync is disabled for
these users (see capture/sync providers); when they manually press Sync we
surface this trade-off and let them opt in per their choice.

Returns `true` when the sync should proceed. For non-custom-STT users this is
a no-op that always returns `true` (no dialog).
