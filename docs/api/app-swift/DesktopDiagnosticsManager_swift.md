# `DesktopDiagnosticsManager.swift`

<small>`DesktopDiagnosticsManager.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/DesktopDiagnosticsManager.swift)</small>

## enum `DesktopHealthEventName : String`

## enum `DesktopFallbackOutcome : String`

## enum `DesktopStateAuthoritySeam : String`

## enum `RealtimeProviderCloseTurnOutcome : String`

The immediate customer-turn/recovery decision made after a realtime transport
closes. This is deliberately separate from the raw close event: the close is
captured before the controller chooses a replacement, failover, or terminal
path, while this closed set records that decision without provider payloads.

## struct `DesktopHealthSnapshot : @unchecked Sendable`

### `dictionary()`

## extension `ISO8601DateFormatter`

## class `DesktopDiagnosticsManager`

Desktop health telemetry matrix (RealtimeHub pattern — copy for new surfaces):
- **Local log** (`log`): always, with `failure_class` / `recovery_action` / `recovery_result`.
- **Ring buffer** (`record*` → `writeDiagnosticsAttachment`): always via this manager.
- **PostHog** (`desktopHealthEvent`): prod/beta when `trackRemotely` is true (default).
Do not call `AnalyticsManager.desktopHealthEvent` directly — it bypasses the ring buffer.

### `recordAuthTokenStorageFallback(reason: String, updateChannel: String)`

### `recordWalPersistenceDegraded(reason: String, recoveryAction: String, recoveryResult: String)`

### `recordWalWriteFailed(walId: String, reason: String)`

### `recordWalUploadFailed(walId: String, reason: String)`

### `recordAgentRuntimeStaleAliveCheck()`

### `recordAgentRuntimeUnexpectedExit(exitCode: Int32, oom: Bool)`

### `recordApiAuthRetry(endpoint: String, outcome: String)`

### `recordDbLockContention(source: String)`

### `recordChatBridgeModeSwitchTimeout(waitSeconds: Int)`

### `recordBleDecodeDegraded(codec: String, failures: Int)`

### `recordAutomationBridgeBindFailed(port: Int, reason: String)`

### `recordPTTStarted(mode: String, hubActive: Bool, micPermissionGranted: Bool)`

### `recordVoiceToolLatency(toolName: String, provider: String, durationMs: Double, resultBytes: Int)`

Per-tool wall time on a realtime voice turn: from the provider's tool
request to the result being returned — i.e. the "dead air" the user hears
while a tool runs. Instruments where voice latency actually goes (fast
local reads vs. slow backend/RAG round-trips) so optimization targets the
real cost instead of a guess. Bounded dimensions only: `tool_name` and
`provider` are a fixed low-cardinality set; no arguments or output content.

### `markVoiceToolStart(key: String)`

Start a `voice_tool_latency` timer for a realtime tool call (the hub's
transport key). Kept here rather than on the hub so the 1500-line
RealtimeHubController does not grow.

### `finishVoiceToolLatency(key: String, toolName: String, provider: String, resultBytes: Int)`

Stop the timer for `key` and emit `voice_tool_latency`. No-op if no start
was recorded (stale/dropped result).

### `clearVoiceToolStarts()`

Drop any in-flight voice tool timers — called on realtime turn reset.

### `recordPTTCommitted(mode: String, hubActive: Bool)`

### `recordTranscriptionSilentCaptureExhausted(recoveryAttempts: Int)`

Terminal shared-capture failure for listen, manual recording, and Quick Note.
The event intentionally carries only a bounded retry count.

### `recordPTTAttemptLifecycle(_ snapshot: PTTAttemptLifecycleRecorder.Snapshot)`

Record one bounded PTT attempt lifecycle snapshot (see
`PTTAttemptLifecycleRecorder`). Routes through the shared ring buffer.
Emitted remotely (PostHog) for EVERY terminal disposition —
including `failureClass == .committed` — so a release-health query has the
full attempt denominator (success + the causally distinct excluded/failure
classes), not only classified failures. Short tap / quiet discard / user
cancel are bounded `failure_class` values distinct from `capture_never_operational`,
so they cannot inflate a capture-failure rate. This is the authoritative,
privacy-bounded PTT terminal-outcome funnel (#10425); the ambiguous
`floating_bar_ptt_ended` `had_transcript` event is retained only for backward
compatibility and must not be read as a success/failure denominator.

### `recordChatFailure(errorClass: String)`

Records a typed chat failure as a fleet-health metric.

### `recordHotkeyRegistrationFailed(osStatus: Int, keycode: Int, modifiers: Int, isConflict: Bool)`

Records a global-hotkey registration failure surfaced by Carbon
`RegisterEventHotKey`.

This is a hard-terminal failure — the shortcut will not fire on this machine
(typically another app, or a macOS System Settings > Keyboard > Shortcuts
entry — even a disabled one — already owns the combination). Because no
provider, mode, or correctness path switches and there is nothing to fail
open to, the telemetry contract routes this through the incident path, not
`recordFallback`. `isConflict` distinguishes `eventHotKeyExistsErr` (-9878),
which is a property of the user's machine, from other `OSStatus` values.

### `recordVoiceTurnStarted(turnID: String, intent: String)`

### `recordPTTDeviceRouteChanged(recoveryAction: String, recoveryResult: String)`

### `recordScreenEvidenceTerminal(properties: [String: Any])`

A deterministic screen-verification failure reached the user as spoken local text.
`properties` must carry bounded dimensions only (enum raw values, coarse buckets,
provider tag); the spoken string itself is never sent.

### `currentSnapshots()`

### `writeDiagnosticsAttachment()`

### `buildLocalDiagnosticsText(logPath: String, maxLogLines: Int = 500)`

Render the redacted diagnostics bundle as plain text (metadata header,
sanitized health snapshots, redacted recent log tail). Exposed for testing
the redaction guarantee without disk I/O.

### `resetForTests()`

### `clientTelemetryShadowArea(_ area: String)`

Shadow collector area. PostHog keeps its wider area allowlist; the replacement
observation uses the frozen five-value area set.

### `clientTelemetryShadowReason(_ reason: String)`

Unregistered reasons become `unknown` on the shadow observation. PostHog still
buckets those same reasons to `other`.

### `clientTelemetryShadowEndpoint(_ value: String)`
