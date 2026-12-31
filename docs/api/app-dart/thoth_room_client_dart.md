# `room_client.dart`

<small>`thoth/room_client.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/room_client.dart)</small>

## class `RoomRelay`

How to reach the node through Brain when the LAN endpoint is unreachable
(phone and node on different networks). Brain forwards `{method, path,
body}` over the node's persistent `/v1/node/ws` tunnel and returns the
node's response verbatim; the node injects its own token, so only the
user's Brain JWT is needed here.

## class `RoomApiException implements Exception`

## class `RoomClient`

### `link(String brainToken)`

Portal sign-in: Brain username/password → node local token (ownership-gated).
Link with the Brain session token — no node password needed. The node
verifies the account owns this device via Brain `/v1/devices` and
returns its local token. Used by the BLE auto-onboarding flow.

### `probe()`

Anonymous liveness probe for the onboarding flow — no token required.
In relay mode, probes the tunnel instead (200 = node answered).

### `login(String username, String password)`

### `listTasks()`

### `taskChatLog(String id)`

## class `RoomEvent`
