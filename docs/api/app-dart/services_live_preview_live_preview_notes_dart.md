# `live_preview_notes.dart`

<small>`services/live_preview/live_preview_notes.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/live_preview/live_preview_notes.dart)</small>

## enum `LivePreviewNotesResult`

The outcome of one on-device notes attempt, as telemetry reports it (no text).

## class `LivePreviewNotes extends ChangeNotifier`

The on-device notes of one live preview session: [LivePreviewController.notes].

Listens to the preview, drafts bullets on the throttled cadence and clears
with it (capture stop, account change and the controller's own
conversation-gap clear all empty the preview lines, which resets this).
The preview and the notes never leave the phone and are never logged.

### `attach(LivePreviewController preview)`

### `_startCadence()`

The once-a-minute re-check runs only while there are preview lines: a
session with nothing to draft never wakes the cadence.

### `_stopCadence()`

### `detach()`

### `_onPreviewChanged()`

### `_reset()`

### `_consider(LivePreviewController preview)`

### `_run(LivePreviewController preview, int words, DateTime at)`

### `dispose()`

## Functions

### `methodChannelLivePreviewNotes(String text, String language)`

Apple Foundation Models (iOS 26+) over `com.omi/live_preview_notes`. The
text crosses to native and back and goes nowhere else; native never logs it.
Returns null when AFM is unavailable (older iOS, Apple Intelligence off).
