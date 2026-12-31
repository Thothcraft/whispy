# `local_preview_admission.dart`

<small>`services/live_preview/local_preview_admission.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/live_preview/local_preview_admission.dart)</small>

## class `AudioTapListeners`

Extra listeners on a capture audio tap. The capture's single nullable slot
stays its existing owner's (onboarding); listeners get the same snapshot
after it, and a failing listener never reaches the capture path.

### `emit(List<int> bytes, void Function(List<int> bytes)? primary)`

## class `HeldPendantFrame`

One pendant frame bound for the socket: its payload and, when the safety WAL
positioned it, the evidence frame that carries the same bytes.

## enum `LocalPreviewClientRefusal`

Why this client does not ask for local preview on a socket: per-session
stable conditions under which its routing could not journal pendant audio,
so an admitted session would stream to the cloud anyway. Closed set.

## enum `LocalPreviewVerdictOutcome`

How a socket that declared local preview was settled. Closed set.

## class `LocalPreviewVerdictReport`

One measurement per declaring socket (observational only).

## class `LocalPreviewAdmission`

Capture's socket-scoped local-preview state: whether the server admitted
this socket, and which pendant frames must not reach it yet.

### `_cancelDeadline()`

### `_latchTimeout(void Function(HeldPendantFrame frame)? send)`

### `_deadlinePassed()`

### `_report(LocalPreviewVerdictOutcome outcome)`

### `Function() install(LivePreviewController live, AudioTapListeners device, AudioTapListeners phone)`

Wires [live] to both taps. Returns the matching teardown.

### `_set(bool value)`

### `revoke()`

Socket closed or reconnecting: lines are kept for a quick re-grant. Held
frames stay queued for the replacement socket's verdict (bounded); only
capture end or an account change discards them.

### `_keepUntilDurable(List<HeldPendantFrame> frames, void Function(HeldPendantFrame frame) send)`

Granted held frames: WAL-accepted ones are kept off the socket as copies
while there is room; anything else (not WAL-accepted, or past the cap)
goes to the socket now, oldest first. Nothing is ever evicted.

### `_holdingForVerdict()`

### `_flush(void Function(HeldPendantFrame frame) send)`
