# `rayban_meta_discoverer.dart`

<small>`services/devices/discovery/rayban_meta_discoverer.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/discovery/rayban_meta_discoverer.dart)</small>

## class `RayBanMetaDiscoverer extends DeviceDiscoverer`

Discovers Ray-Ban Meta glasses.

Full mode (Meta Wearables Device Access Toolkit linked and registered):
lists the glasses the toolkit reports. Audio-only fallback (no toolkit in
this build): lists the user's persisted Bluetooth HFP input by stable UID,
or a precisely name-matched input as a setup convenience. Self-gating —
yields nothing on unsupported platforms or builds, which is the repo's
idiomatic feature gate.

### `audioOnlyDeviceForInput(BluetoothHfpInput input)`

### `looksLikeMetaGlasses(String portName)`

Explicit product-name match for the audio-only fallback. Without the
toolkit the HFP port name is the only identity signal, so match Meta's
product names precisely rather than anything containing 'glass'.

### `stop()`
