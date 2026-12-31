# `capture_system_surface.dart`

<small>`services/capture/capture_system_surface.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_system_surface.dart)</small>

## class `CaptureSystemSurface`

Projects the existing capture owner into an OS presentation. Owns only the
presentation clock and delivery, never audio, recovery, or mute authority.

### `start()`

### `_stateKey(Map<String, Object?> value)`

What the card shows, apart from the busy and failure marks. The OS draws the
running time and wave; only a frozen elapsed time is significant.

### `_armHourMark(Map<String, Object?> value)`

The card's timer stops at the end of its range, the next full hour, until an
update extends it, so a running card is republished just after each hour.

### `_act(Map<String, Object?> request)`

### `close()`
