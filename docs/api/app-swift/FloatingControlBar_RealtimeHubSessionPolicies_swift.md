# `RealtimeHubSessionPolicies.swift`

<small>`FloatingControlBar/RealtimeHubSessionPolicies.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubSessionPolicies.swift)</small>

## struct `RealtimeLocalProfileTurnPlan : Equatable`

Deterministic provider decisions for the hermetic desktop profile. This type
is absent from release builds and is reachable only through `ptt_test_turn`.

## struct `Spawn : Equatable`

## enum `RealtimeProviderOutputPresentationPolicy`

Audio and text are two transports for the same response. Keeping every
presentation gate here prevents one transport from exposing output the other
correctly withheld.

## enum `Disposition : Equatable`

## enum `RealtimeHubProviderLogTag`

Logging must distinguish an unbound handoff from an actual OpenAI session.
During a controller-owned reconnect, `sessionProvider` is briefly nil while
the next physical provider is being selected. Treating that as OpenAI made
a Gemini-only turn look like a voice/provider switch in diagnostics.

## enum `RealtimeHubCloseCategory : String`

Safe, non-sensitive classification for realtime WebSocket teardown messages.

Gemini can idle-close warm sessions with WebSocket 1008 after the socket has
lived for a while, and OpenAI has a known maximum-session-duration close.
OpenAI's transport can also surface an already-retired socket as an ENOTCONN
("Socket is not connected") write race, typically right after the 60-minute
rotation. All of these expected lifecycle paths should re-warm quietly rather
than surface as production errors. Fast 1008 closes are different: they
usually mean provider policy/auth/config rejection and should still be
reported, but with a stable category instead of raw provider text.

## enum `RealtimeHubSessionRotationPlan : Equatable`

The controller owns transport replacement, while the voice-turn reducer owns
any active logical turn. Keeping this plan typed prevents provider-close text
from leaking into lifecycle decisions outside the classifier boundary.

## struct `RealtimeHubFailureReportingPlan : Equatable`

## class `RealtimeHubTransportReplacementGate`

### `waitUntilIdle()`

### `cancel()`

## enum `RealtimeHubSchemaRefreshPlan : Equatable`

Realtime provider tool schemas are immutable per physical session. A
directed-agent capability change therefore needs a fresh socket, but a PTT
turn already buffered behind its canonical context refresh remains owned by
the reducer and must be replayed on that fresh socket.

## enum `RealtimeHubSchemaRefreshPolicy`

## enum `RealtimeHubCloseClassifier`

## enum `RealtimeHubCommitResult : Equatable`

## enum `RealtimeHubCommitOwnershipPolicy`

## struct `RealtimeProviderToolResult : Equatable`

## enum `RealtimeProviderToolResultPolicy`

## struct `RealtimeHubLifecycleSnapshot : Equatable`

## enum `RealtimeHubLifecyclePolicy`

## enum `RealtimeHubOwnerScope : Equatable, Sendable`

Immutable account identity attached to a realtime socket, its context, and
every token mint that may create or replace it. `signedOut` is a real scope,
distinct from the absence of a session, so a later sign-in cannot inherit a
socket that was warmed from signed-out/BYOK state.

### `isCurrent(currentOwnerID: String?)`

## struct `RealtimeHubOwnerBoundarySnapshot : Equatable`

## struct `RealtimeLocalProfileTransportAuthority : Equatable`

Exact non-production capability for the hermetic local-profile transport.
A process-wide "test mode" boolean is not enough: the authority is bound to
one physical session and one immutable owner scope, so a replaced socket or
an owner transition cannot inherit the provider-warm bypass.

## enum `RealtimeHubOwnerFence`

Shared owner policy used by warm reuse, delayed mint completion, and
barge-in replacement. Keeping these three paths on one decision surface
prevents a future reconnect path from accidentally weakening the fence.

## enum `RealtimeNativeAudioScheduleFailureAction : Equatable`

## enum `RealtimeHubToolFailureKind : String, Equatable`

## struct `RealtimeHubToolFailure : Equatable`

### `userFacingOutput(base: String)`

## enum `RealtimeHubReconnectIdentityPolicy`

A physical socket replacement must not invalidate the logical response
identity carried by buffered PTT input. The fresh session replays that
buffer with this response ID, and its callbacks must remain attributable to
the same reducer-owned turn. Ordinary teardown deliberately clears it.

## enum `RealtimeHubEventOwnership`

## enum `Admission : Equatable`

## enum `VoiceAudioIngressOwnership`

## enum `RealtimeHubErrorOwnership`

## enum `RealtimeHubBargeInAction : Equatable`

## enum `RealtimeProviderTurnDoneDisposition : Equatable`

## enum `RealtimePostToolContinuationControllerAction : Equatable`

The session reports an immutable continuation-start fact; only the controller may turn it
into a reducer terminal event. This keeps an old session callback from owning a replacement
voice turn while making genuine no-answer exhaustion fail promptly rather than time out.

## enum `RealtimeHeadlessPTTSessionSwapPolicy`

A headless harness may retry only a turn whose request was actually lost.
Once the kernel has accepted a canonical spawn receipt, a session refresh is
expected completion work and replaying would create a second child run.

## enum `RealtimeHeadlessPTTCompletionPolicy`

A headless PTT probe is successful only when the same physical turn reaches a
terminal reducer state. Persistence diagnostics arrive earlier, while native
playback may still be draining, so treating them as completion hides exactly the
cut-off and fallback regressions this harness is meant to catch.

## enum `RealtimeHubBargeInContinuity`

## enum `Outcome : Equatable`

## enum `RealtimeHubWarmPresencePolicy`

Presence-gated warming. The warm hub socket exists so PTT answers instantly
while the user is at the machine. Gemini idle-closes a silent socket every
~150s, and each re-warm re-bills the full session context (~18.5k tokens
measured on a 37k-char context) — 24/7, per running app, whether or not the
user is even at the computer. Fleet-wide that loop is what tripped the
project's Gemini spend throttle (close 1011 "exceeded your current quota")
and flipped every user's voice to OpenAI. Deferring re-warm while the user
is away keeps the latency guarantee whenever they are present: warming
resumes on the first returned input event, seconds before any realistic PTT
press, and a cold PTT still has the bounded warm-wait + cascade fallback.

## enum `RealtimeProviderCloseRecoveryAction : String`

## enum `RealtimeProviderCloseRecoveryResult : String`
