# `battery_widget_service.dart`

<small>`services/battery_widget_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/battery_widget_service.dart)</small>

## class `BatteryWidgetService`

Service that bridges device state from Flutter to the iOS lock screen WidgetKit extension.

Writes battery and mute state to shared App Group UserDefaults so the
lock screen widget can read it.

### `_publishNative(Map<String, Object> info)`

### `updateChargingState(bool isCharging)`

Whether the device is on its charger, for the Home Screen widget's "Omi · charging".

### `updateMuteState(bool isMuted)`

Update only the mute state without changing other widget data.
