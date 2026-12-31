# `saved_ble_peers.dart`

<small>`thoth/saved_ble_peers.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/saved_ble_peers.dart)</small>

## class `SavedBlePeers`

### `save(String key, String id)`

Persist [id] under [key], arm native auto-connect for it, and ask
for a CompanionDeviceManager association ONCE EVER per device —
a dismissed dialog must not re-prompt on later onboard attempts.

### `forget(String key)`

Drop the saved id and disarm native reconnect for it.

### `arm(String id)`

Arm native saved-reconnect for one BLE address (idempotent):
manageDevice registers it with the foreground service, then
autoConnect-style retries + appear events reconnect on advert.

### `armAll()`

Arm every saved peer — call at app start and on resume so a
powered-on room node or watch links without user interaction.
