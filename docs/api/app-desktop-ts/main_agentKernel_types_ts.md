# `types.ts`

<small>`main/agentKernel/types.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/types.ts)</small>

## type `ProviderBoundary = 'managed_cloud' | `local_user:$`

Attempt lifecycle state — same closed set as {@link RunStatus}.
Whether a run only answers (`ask`) or may take actions (`act`).
Whether a session may orchestrate sub-agents (`coordinator`) or is a leaf.
Provider trust boundary: Thothcraft-managed cloud, or a user-local adapter.

## interface `SurfaceConversation`

Policy outcome recorded for a context access.
A surface-scoped conversation that maps an external ref to an agent session.

## interface `ConversationTurn`

A single user/assistant turn within a surface conversation.

## interface `CompletionDeltaCheckpoint`

Per-surface high-water mark used to compute completion deltas.

## interface `WorkstreamArtifactVersion`

A versioned workstream artifact (append-only version history per logical key).

## interface `WorkstreamArtifactHead`

The current head version for a workstream logical key.

## interface `WorkstreamContinuationCheckpoint`

A cross-runtime continuation checkpoint used to resume a workstream.

## interface `AgentSession`

An agent session — the root grouping for runs, bindings, and events.

## interface `AgentRun`

A single agent run within a session.

## interface `RunAttempt`

One execution attempt of a run (single active attempt per run — INV-AGENT).

## interface `AdapterBinding`

A binding from a session to an adapter's native session (one active per pair).

## interface `AgentEvent`

An append-only event on the session/run/attempt timeline.

## interface `AgentArtifact`

A reference-only artifact record (blobs live in the artifact storage layer).

## interface `DesktopContextPacket`

A redacted, TTL-bound packet of desktop context offered to a coordinator.

## interface `DesktopCoordinatorDispatch`

A user-facing coordinator decision (approval, routing, recovery, review, …).

## interface `DesktopArtifactDelivery`

A pending/attempted delivery of an artifact to a destination surface.

## interface `DesktopMemoryCandidate`

A proposed memory fact awaiting user resolution.

## interface `DesktopTaskCandidate`

A proposed task change awaiting resolution and backend delivery.

## interface `DesktopContextAccessLog`

An audit-log entry recording a context read and its policy decision.

## interface `DesktopAttentionOverride`

A per-subject user override that hides or snoozes an attention surface.

## interface `AgentDelegation`

A parent→child delegation edge between two runs.

## interface `AgentGrant`

A capability grant scoped to a session (and optionally a run).

## interface `StartupReconciliationResult`

Summary of the work done by {@link AgentStore.reconcileStartup}.

## interface `AgentStore`
