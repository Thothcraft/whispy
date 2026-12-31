# `capture_seams.dart`

<small>`services/capture/capture_seams.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_seams.dart)</small>

## class `CaptureScheduling`

Controllable external boundaries for the capture pipeline.

CaptureController and the phone WAL resolve real I/O through these narrow
constructor-injected seams; every default below reproduces the previous
global-singleton behavior exactly. Deterministic capture/recovery scenarios
substitute scripted implementations so the production decision path runs
against controlled time, connectivity, scheduling, and auth — never a wall
clock or a live socket.

This is deliberately NOT a service locator: each seam covers one external
effect and is injected where the effect is consumed.
Timer creation boundary.

Scenarios substitute a manual scheduler so periodic work (socket keep-alive,
WAL chunk/flush, cooldowns) advances only when the scenario advances virtual
time, and so cleanup can assert no timer is left pending.

## class `WallClockCaptureScheduling implements CaptureScheduling`

Production [CaptureScheduling]: the dart:async timer factories.

## class `BleBridgeCaptureListeners implements CaptureBleListeners, CaptureIngressPort`

Production [CaptureBleListeners] over the shared [BleBridge] singleton.

### `setCaptureAuthorized(String deviceId, bool authorized)`

## class `CaptureAuthBoundary`

Auth identity boundary for the capture pipeline.

Covers the production reads of [AuthService] on the recovery path:
whether a reconnect may run, the bounded refresh after the server rejects
a token (websocket close code 4001), and the terminal sign-out when the
server closes because the account is being deleted (close code 4005,
[accountDeletionWebSocketCloseCode]).

## class `CaptureConnectivityBoundary`

Connectivity boundary.

Production reads the shared [ConnectivityService]; scenarios substitute a
controlled initial state, change stream, and probe so network loss/reconnect
schedules are deterministic.
