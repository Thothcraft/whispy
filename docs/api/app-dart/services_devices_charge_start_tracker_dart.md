# `charge_start_tracker.dart`

<small>`services/devices/charge_start_tracker.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/charge_start_tracker.dart)</small>

## class `ChargeStartTracker`

A reconnect's initial battery read is not a new charge-start edge.
Keep the last observation per device across link loss.

### `observe(String deviceId, bool? charging)`
