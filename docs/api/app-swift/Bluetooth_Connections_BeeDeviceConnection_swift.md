# `BeeDeviceConnection.swift`

<small>`Bluetooth/Connections/BeeDeviceConnection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Bluetooth/Connections/BeeDeviceConnection.swift)</small>

## class `BeeDeviceConnection : BaseDeviceConnection`

Device connection implementation for Bee devices
Uses AAC audio codec with ADTS framing
Ported from: omi/app/lib/services/devices/bee_connection.dart

### `handleControlResponse(_ data: [UInt8])`

Parses one physical control notification. Internal for deterministic
command-correlation tests without Bluetooth hardware.

### `processAudioPacket(_ data: [UInt8])`

Process AAC audio packet with ADTS framing.

Drains **every** complete ADTS frame the notification completed, not just
the first. A single notification can carry (or complete, after resync)
more than one frame; returning only the first left the rest buffered until
the next notification arrived — shifting all subsequent audio ~64ms/frame
late and discarding any surplus complete frames on stop. A genuinely
partial trailing frame still stays buffered (nextADTSFrame returns nil),
so it is completed by the next notification as before.

### `getBatteryState() async -> (level: Int, isCharging: Bool)`

Get battery state including charging status
