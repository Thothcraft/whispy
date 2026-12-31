# `ble_device_source.dart`

<small>`services/audio_sources/ble_device_source.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/audio_sources/ble_device_source.dart)</small>

## class `BleDeviceSource implements AudioSource`

Audio source for Omi/OpenGlass BLE devices.

BLE devices prepend a 3-byte firmware header to each audio packet:
[packet_id_low, packet_id_high, packet_index]

This source strips the header to produce headerless audio payloads
and uses the header bytes as the sync key for WAL frame matching.

### `processBytes(List<int> rawBytes)`

### `getSocketPayload(List<int> rawBytes)`
