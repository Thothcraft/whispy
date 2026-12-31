# `AgentRuntimeProcess.swift`

<small>`Chat/AgentRuntimeProcess.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/AgentRuntimeProcess.swift)</small>

## extension `Notification .Name`

## actor `AgentRuntimeStartupSingleFlight <Key: Equatable & Sendable, Output: Sendable>`

Shares one asynchronous runtime launch across every client admitted while
that launch is suspended. The key is deliberately exact (owner-session
authorization plus authority epoch), so work admitted under a newer owner
generation never joins an older credential-bearing launch.

### `participantCountForTesting()`

### `hasActiveAttempt()`

A reducer can enter `.starting` just before the owning task reaches this
actor. Callers must distinguish that short launch-admission window from a
real in-flight launch; treating both as "wait for init" strands the first
launch forever.

## enum `AgentRuntimeStartupAdmission`

Decides whether a caller joins an existing launch. `.starting` alone is not
sufficient evidence: the reducer records admission before the single-flight
actor has installed its attempt, and the first launcher must proceed.

## class `AgentRuntimeStdoutChunkReader : @unchecked Sendable`

Serializes the pipe read and sequence assignment performed by Foundation's
readability callback. The callback may be re-entered on different threads;
sequencing only after `availableData` would still allow a later read to be
delivered first if the earlier callback were preempted between those steps.

### `read(from handle: FileHandle) -> (sequence: UInt64, data: Data)`

## enum `AgentRuntimeKernelContractTimeoutPolicy`

Kernel context needs a bounded but startup-tolerant readiness budget. These
requests only establish the pinned session and rendered context; they never
run the user's model query, which is tracked on its own request path.

## struct `AgentRuntimeOrderedStdoutBuffer`

Actor-owned reorder and framing buffer for the runtime's JSONL stdout.
Tasks created by a readability callback are not scheduling-ordered, so an
N+1 chunk can reach the actor before N. Hold later chunks until every prior
sequence is present, then extract complete lines from the canonical order.

## class `DebugSuspendControl : @unchecked Sendable`

Thread-safe, actor-independent holder for the debug suspend/resume (SIGSTOP /
SIGCONT) state used by the non-prod stall harness.

`AgentRuntimeProcess.sendJson()` does a *blocking* stdin write. If the agent is
frozen (SIGSTOP) and a query fills the ~64KB pipe buffer, that write blocks the
actor — so if the resume (SIGCONT) were also actor-isolated it could never run,
deadlocking the agent permanently. Routing the SIGCONT through this lock-guarded
holder keeps it off the actor, so resume/auto-resume always fire even while the
actor is stuck writing to the frozen process. Generation-guarded so a stale
auto-resume can't SIGCONT after an explicit resume or a newer suspend.

### `arm(pid: pid_t)`

Record a SIGSTOP; returns the generation for its safety auto-resume timer.

### `resume()`

Explicit resume: SIGCONT the armed pid and, on success, advance the
generation (cancelling the pending auto-resume). Returns the resumed pid, or
nil if nothing was armed or the SIGCONT failed. On failure the state stays
armed so the safety auto-resume can still recover the process. The signal is
sent OUTSIDE the lock — never invoke the injectable closure while holding it.

### `autoResume(generation: UInt64)`

Safety auto-resume: SIGCONT only if this generation is still the armed one.
Signal sent outside the lock; state cleared only on a successful send.

### `disarm()`

Clear on process teardown so a later resume can't SIGCONT a reused pid.
`closePipes()` calls this on every teardown/relaunch path; the only residual
window (OS reaping the pid before teardown runs) is benign — SIGCONT to a
process that isn't stopped is a no-op — and the whole flow is non-prod only.

## actor `AgentRuntimeProcess`

### `diagnosticsSnapshot()`

### `isReadyForDirectControl()`

Read-only admission probe for UI recovery loops. A process handle alone
is not enough: direct control is valid only after the JSONL handshake.

### `runtimeOwnerAuthorityStatus()`

### `registeredDirectedProviderIDs()`

The Node registry is the authority for adapter activation. Swift must not
re-run local executable detection before advertising a realtime provider.

### `unregisterClient(clientId: String)`

### `setAuthorizedRealtimeToolHandler(_ handler: AuthorizedRealtimeToolHandler?)`

### `requestProviderAuth()`

Settings' Connect Claude control. The runtime answers with `auth_required`
carrying a sign-in URL; a token that expires mid-turn produces none.

### `setJournalTurnChangedHandler(_ handler: JournalTurnChangedHandler?)`

### `journalTurnChangedHandlerCount()`

### `dispatchJournalTurnChangedForTesting(_ turn: KernelJournalTurn)`

Test-only projection seam; production events arrive from omi-agentd.

### `bridgeLifecycleSnapshotForTesting()`

Test-only observation seam for lifecycle events that production receives
through the JSONL runtime boundary.

### `debugSuspendStream(durationMs: Int)`

Freeze the agent's stdio stream by sending SIGSTOP to the node bridge
process. With the process paused it emits no further events, so an in-flight
chat send stalls exactly like a hung ACP subprocess — driving the
StallDetector to `.stalled` (20s) and, if held long enough, ChatProvider's
60s send watchdog (CHAT-02). A safety auto-resume fires after `durationMs`
(hard-capped) so the process can never stay frozen if `debugResumeStream`
is never called. Non-production bundles only.

### `recordLifecycleJournalMutation(_ turn: KernelJournalTurn)`

A terminal kernel turn is a durable replay boundary. Feed the reducer at
the runtime boundary rather than maintaining a second ad-hoc set in each
chat or PTT surface.
Shared only with the Chat-first journal extension so every journal-owned
mutation reaches the same lifecycle reducer boundary.

### `consumePendingStartFailureDiagnostics()`

### `sendJson(_ dict: [String: Any])`

### `append(_ url: URL)`

## struct `RuntimeHandshake : Equatable, Sendable`

## struct `DiagnosticsSnapshot : Equatable, Sendable`

## struct `RuntimeOwnerAuthorityStatus : Equatable, Sendable`

### `isSynchronized(ownerID: String, requiresCredentials: Bool)`

## struct `RuntimeMessage : @unchecked Sendable`

## struct `RequestKey : Hashable, Equatable, Sendable`

## Functions

### `reset(generation: UInt64)`

### `markIfConfirmed(_ text: String, generation: UInt64)`

### `markConfirmed(generation: UInt64)`

### `isConfirmed(generation: UInt64)`
