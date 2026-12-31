# `capture_wedge_monitor.dart`

<small>`services/capture/capture_wedge_monitor.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_wedge_monitor.dart)</small>

## class `CaptureWedgeEpisode`

## class `CaptureStorageAtRisk`

Phone-disk admission failures engaged: new recordings cannot be written until
space frees or retention changes. A slow-burn problem, so it lives in
Activity's Needs attention section, never in a banner.

## class `CaptureUploadStall`

A WAL backlog with no upload progress for
[CaptureWedgeMonitor.uploadSilenceThreshold]: the recordings wait on the
phone, safe but not moving. Listed in Activity's Needs attention section.

## class `CaptureSyncSilence`

No sync activity at all — no BLE audio, no WAL accepted by the server, no
batch finalized — for the sync health watchdog's stall threshold. Declared
and ended only by the watchdog's evaluation, so Activity's Needs attention
row and the out-of-app stall alert speak for the same condition (#15501).

## class `CaptureWedgeMonitor extends ChangeNotifier`

### `_updateUnseenCaptureAttention()`

Activity showed its capture attention rows: the bell goes dark until a new
episode arrives. In memory only — after a restart the live observations
re-declare any condition that still holds.

### `notifyListeners()`

### `_clearCaptureAttention()`

Ends the slow-burn rows the way their episodes end: resolved, dismissed, or reset.

### `clearStorageAtRisk()`

Ends the storage row the way its own condition ends: the disk admitted a
write again (or the retention diagnostic stopped reporting a risk). Upload
progress must not clear it — a full disk keeps refusing recordings while
an unrelated backlog drains. The retention fingerprint resets so a risk
that re-reports after a clear re-engages the row instead of being ignored.

### `_endStorageAtRiskRow()`

Ends a storage row engaged by disk-admission failure without touching the
retention fingerprint: the caller has a fresher observation whose telemetry
dedupe must hold, and whose reason differs, so a returning disk failure
re-engages the row on its own fingerprint.

### `_resolveStorageEpisodeIfAny()`

A storage row ending with its own condition also ends the local-WAL
episode that declared it: the capturing page's banner must stop reporting
a recovered storage problem, and `_canDeclare` must let a later disk
incident start a fresh recovery. The upload-silence telemetry episode is
independent and stays for `onUploadCompleted` to later resolve on its own
terms.

### `setNativeIngressOwner(String deviceId, bool active)`

### `observeIngressHealth(String deviceId, CaptureIngressHealth? health)`

Native owns this recovery. Never start a second BLE retry from the banner
projection, or let a transcript resolve an ingress failure.

### `onSocketBytesSent(int handle, int byteCount)`

Accounts bytes accepted by an open transcription socket. A connected
socket is not evidence of backend progress, so the periodic watchdog can
declare a wedge even when the socket never closes.

### `onBleIngressBytes(String deviceId, int byteCount)`

Counts BLE notification payloads for an open capture session. Socket
sends are a different counter: a connected socket with nothing on the
radio must not look like a quiet transcript.

### `setTranscriptExpected(int handle, bool expected)`

Batch owns transcription while BLE ingress still needs liveness checks.
A live handback starts a fresh transcript deadline without inventing text.

### `onTranscriptObserved(String deviceId)`

Records an actual transcript outcome for every currently open socket for
this device. Transport bytes alone are not proof that transcription is
alive; this signal is deliberately separate from binary-byte accounting.

### `_endUploadStall()`

### `runConnectedWatchdog()`

### `onUploadCompleted()`

### `markPromptShown()`

### `retryVisibleEpisode()`

### `dismissDeviceEpisode(String deviceId)`

### `dismissVisibleEpisode(String deviceId)`

Dismisses only the episode the reader dismissed — the visible prompt. A
telemetry-only episode for the same device (an upload-silence observation,
say) is a separate recovery operation: erasing it would silently cancel
its eventual resolved event and let later observations redeclare it as a
new incident. [dismissDeviceEpisode] remains the full reset for an
intentional disconnect.

### `reset()`

### `dispose()`

### `_canDeclare(_DeviceWedgeState state, String trigger)`

### `_defersBleRetryToNativeIngress(CaptureWedgeEpisode episode)`

### `_attemptRecovery(CaptureWedgeEpisode episode)`

### `_safeTrack(String event, Map<String, Object> properties)`

### `_longestOpenSession(String deviceId)`

### `_secondsSince(DateTime? at)`

## class `_DeviceWedgeState`

## class `_OpenCaptureSession`
