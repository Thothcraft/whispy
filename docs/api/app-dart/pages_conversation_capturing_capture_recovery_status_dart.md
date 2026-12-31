# `capture_recovery_status.dart`

<small>`pages/conversation_capturing/capture_recovery_status.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_capturing/capture_recovery_status.dart)</small>

## class `CaptureRecoveryStatus extends StatelessWidget`

The live page's one line about a capture wedge, directly under the header: what is wrong,
then the action. No card and no dismiss; the line leaves on its own when audio flows again
(or the reader retries).

The header carries the state (it reads "Reconnecting" during an acute episode, see
[CaptureRecoveryStatus.overridesHeader]); this line names the cause. Tapping the message
opens the details sheet. "Reconnect" (or "Retry sync" for a storage episode) retries the
episode in place, the same recovery the monitor runs on its own; it never navigates, because
no settings page can fix a stalled BLE link from where the reader stands. An
`ingress_recovery_failed` episode gets no action: the app owns that recovery and a Dart-side
retry would no-op, so the line informs and explains instead.

### `_retry(CaptureWedgeMonitor wedge)`

### `build(BuildContext context)`

## class `CaptureWedgeAppBar extends StatelessWidget implements PreferredSizeWidget`

The live page's header, listening to the wedge monitor on its own so a stall re-labels it
without rebuilding the transcript. While an acute link episode is open and the page would
otherwise read live, the header reads "Reconnecting": audio is not reaching the app, and the
[CaptureRecoveryStatus] line under it names why. A reader pause or a call keeps its own label.

### `build(BuildContext context)`
