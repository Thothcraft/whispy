# `capture_uplink_policy.dart`

<small>`services/capture/capture_uplink_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_uplink_policy.dart)</small>

## extension `_CaptureUplinkPolicy on CaptureController`

Pendant uplink effects share the existing admission and session owners.

### `_reconcileTranscriptionKeepAlive()`

Reconcile both the staged BLE activation and its committed ownership.
Socket setup/close may have tried to arm before deviceRecord existed.

### `_getReconnectAudioCodec(String deviceId)`

A BLE codec request must not hold the serialized KeepAliveTick forever.
Timing out this read (rather than dispatch) leaves no late socket effects.

### `_recoverCaptureRestoreMarkers()`

### `_resumeSilenceLogged()`

### `_dispatchWithResumeFence(CaptureEvent event)`

Avoid committing mid-drain when possible. Transport reconciliation below
owns correctness: another scope can rise after this check, even between
coalesced passes of one wake.

### `_fenceUplinkForSync()`

Every skipped transport attempt leaves demand, including attempts in a
staged resume. Reconciliation waits for that transition to commit before
inspecting CURRENT ownership; it never replays a policy write or mint.

### `_reconcileFencedUplink()`

### `_cancelUplinkAudio()`

### `_armUplinkSilence()`

### `_pauseDeviceTailBody()`

### `_resumeDeviceTailBody()`
