# `device_transport.dart`

<small>`services/devices/transports/device_transport.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/transports/device_transport.dart)</small>

## class `DeviceTransport`

Abstract transport layer for device communication
Provides a unified interface for different communication protocols (BLE, WatchConnectivity, etc.)

## enum `DeviceTransportState`

## class `OrphanAudioRoute`

Pendant audio that reached a transport while no capture listener held the
stream. The GATT notification subscription outlives Dart listeners, and a
legacy pendant does not write its own storage while subscribed, so these
packets exist nowhere else. Capture installs [sink] and persists them.
