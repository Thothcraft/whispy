# `audio_download_progress_sheet.dart`

<small>`pages/conversation_detail/widgets/audio_download_progress_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/audio_download_progress_sheet.dart)</small>

## enum `AudioDownloadState`

## class `AudioDownloadSheetHandle`

A presented audio-download progress sheet.

The sheet owns its lifecycle: [close] pops it with the sheet's **own** context and does nothing
once it is gone, so a late close can never pop the page underneath. Back, the scrim and the
Cancel button all mean cancel: [cancel] runs `onCancel` once and closes the sheet.

### `cancel()`

Cancels the download (once) and closes the sheet.

### `close()`

Closes the sheet if it is still open. Safe to call any number of times.

## class `AudioDownloadProgressSheet extends StatelessWidget`

The content of the audio-download sheet: a progress ring, the stage, and Cancel while work runs.

### `_title(BuildContext context)`

### `_buildIndicator()`

### `build(BuildContext context)`
