# `RealtimeHubController+SessionLifecycle.swift`

<small>`FloatingControlBar/RealtimeHubController+SessionLifecycle.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubController+SessionLifecycle.swift)</small>

## extension `RealtimeHubController`

### `ensureWarm(userInitiated: Bool = false)`

Open the WS now if it isn't already (no-op if already warm). BYOK → connect
client-direct with the user's key. Otherwise, if signed in → mint a server-side
ephemeral token and connect with it.
`userInitiated: true` = direct user intent (PTT, automation, waitUntilActive);
see `admitWarmRequest` — passive callers cannot clear an away deferral.
Automatic keep-warm (idle remint, reconnect, presence return, launch) must
not mint a managed session when the entitlement decision is `.planGated`.

### `removeTrackedExternalRunTerminalization(_ id: UUID)`

### `voiceTurnDidTerminate(turnID: VoiceTurnID)`

### `voiceSessionContext(for ownerScope: RealtimeHubOwnerScope)`

Exact context material selected and rendered by the kernel for realtime.

### `prefetchVoiceContextSnapshotIfNeeded(forceRefresh: Bool = false)`

### `awaitVoiceContextReadiness()`

### `refreshVoiceContextSnapshot()`

### `updateRegisteredDirectedProviders(_ providers: [String])`

### `reconcileWarmSessionForCurrentRequirement()`

### `scheduleIdleVoiceContextRefresh()`

Refresh a warm socket only after context updates settle. This is a
trailing debounce: the task re-reads the latest snapshot before a single
replacement, so a streamed chat response cannot rotate the voice socket
once per chunk. A PTT-owned buffer takes the immediate path above.

### `beginTransportRebindForActiveInputIfNeeded()`

### `finishContextFreshInputOnCurrentSession()`

Drains a PTT input held while the canonical context snapshot was refreshed
onto the already-warm provider. This shares the same reducer fences and
ordered replay path as a physical reconnect without needlessly replacing a
fresh socket.

### `importLegacyVoiceJournalIfNeeded()`

Imports at most 200 entries per pass from the retired Swift queue. This is
an upgrade-only reader: successful entries move into the kernel journal and
are deleted from UserDefaults; no new entry is ever written here.

### `finalizeJournal(turnID: VoiceTurnID, identity: VoiceEffectIdentity)`

Completes the reducer-owned journal fence only after the canonical kernel
has acknowledged this turn's stable idempotency key. Merely enqueueing the
durable outbox entry is not logical success.

### `teardownSession(preservingReconnectAudio: Bool = false)`

### `clearBargeInReplacementState()`

### `prepareBargeInReplacement()`

### `remintReplacementSessionForBargeIn(provider: RealtimeHubProvider)`

### `finishBargeInReplacementAfterSessionReady()`

### `finishSessionReconnectAfterReady()`

Replays a turn captured while a regular warm session was being replaced.
The provider input window opens before replay so Gemini's activity boundaries
and OpenAI's event ownership remain tied to the original PTT turn.

### `failBargeInReplacement(provider: RealtimeHubProvider, reason: String)`

### `flushBargeInReplacementAudioBuffer(_ bufferedChunks: [Data])`

## struct `VoiceSessionContext`
