# `room_provider.dart`

<small>`thoth/room_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/room_provider.dart)</small>

## class `RoomProvider extends ChangeNotifier implements IDeviceServiceSubsciption`

### `RoomProvider()`

### `_onRoomAutoReady(String uuid)`

Native saved-reconnect linked the saved node in the background —
if it's already on Wi-Fi, finish the LAN handoff with no taps.

### `_resetClient()`

### `configure(String newHost, int newPort)`

Save host/port and probe the node. Throws [RoomApiException] on failure.

### `_syncThothStt()`

thothcraft: route pendant transcription to the Edge Brain. STT/TTS/LLM
all live on the brain — room1 carries no inference daemons — so the
custom STT config always points at the brain's multipart
POST /v1/chat/transcribe regardless of node reachability. A user-defined
(non-thoth:) custom STT config is never overwritten.

### `login(String username, String password)`

Brain portal login → node local token. Persisted on success.

### `resetSetup()`

Forget the saved host — sends the Room tab back to BLE-first setup.
Keeps the node token so a re-onboard to the same node just works.

### `setToken(String token)`

Direct token entry (user copies the node token from the dashboard).

### `refresh()`

### `refreshFleet()`

Light-weight fleet refresh for the home header: reachability + BLE
wearable links only (the Room tab's [refresh] pulls the heavy state).

### `unawaited(_tryCloudDiscovery().then((ok)`

### `_tryCloudDiscovery()`

Cloud-announced path: the node heartbeats its LAN endpoint to Brain;
v1/devices flattens it to a top-level `local_api` = {host, port,
token} on each device — connect directly. When the LAN endpoint is
unreachable but the node reports `online`, its Brain WS tunnel still
is — fall back to the relay so the room tab keeps working cross-LAN.
BLE only matters for a node that never got Wi-Fi.

### `_trySubnetDiscovery()`

LAN fallback when the cloud path can't identify the node: sweep the
phone's own /24 for the unauthenticated /api/v1/whoami endpoint —
no mDNS, no BLE, works even on a stale Brain deploy. Batched and
short-timeout so a cold sweep costs ~6s worst case.

### `_sweepPrefix(String prefix)`

Sweep one /24 prefix for whoami; returns the first responder's
announced endpoint ({host, port, token}) or null.

### `_probeWhoami(http.Client client, String host)`

### `ensureDiscovery()`

Keep the shared BLE discovery running until the node is connected,
and wire [onDevices] so room1 auto-onboards when it advertises —
the same "powered on means connected" path the pendant uses.

### `_rediscover()`

### `onDevices(List<BtDevice> devices)`

### `onStatusChanged(DeviceServiceStatus status)`

### `onDeviceConnectionStateChanged(String deviceId, DeviceConnectionState state)`

### `_setStage(String stage, [String? error])`

### `onboardBle(BtDevice device)`

Full auto-onboard for one discovered node:
connect → read status → already on Wi-Fi? link : wait for provision.
On success `host`/`port`/`_token` are persisted and [connected] is true.

### `changeWifi()`

Drop the node's saved Wi-Fi and reopen the credential form — the
phone-side path for changing or disconnecting the node's network.

### `_finishBleOnboard()`

Node is on Wi-Fi: read node-info for its LAN address, point the client
at it, then link the Brain session for the local token.

### `linkBrain()`

Exchange the app's Brain session token for the node's local token
(`POST /api/v1/link`) — the passwordless onboarding path.

### `stopPolling()`

### `modelsFor(String task)`

Registered model ids for a task (e.g. ['presence-snr@1','presence-occ-hier@2']).
The node registry answers {options: {task: [ids]}, active: {task: id}};
the older {task: {models: [{id}], active}} shape is still accepted.

### `activeModelFor(String task)`

### `latestFor(String task)`

Latest prediction dict for a task, from the registry's `latest` block
(keys look like 'presence'|'zone'|'activity' depending on node version).

### `setModel(String task, String model)`

### `createTask(String title, String goal)`

### `runTask(String id)`

### `cancelTask(String id)`

### `dispose()`
