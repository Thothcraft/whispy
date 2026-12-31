# `kernelTypes.ts`

<small>`main/agentKernel/kernelTypes.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/kernelTypes.ts)</small>

## interface `KernelSessionResolutionInput`

## interface `ExecuteAgentRunInput extends KernelSessionResolutionInput`

## interface `KernelRunResult`

## interface `CancelRunResult`

## interface `ListSessionsInput`

## interface `KernelSessionSummary`

## interface `GetRunInput`

## interface `KernelRunDetails`

## interface `InspectArtifactsInput`

## interface `DesktopAwarenessSnapshotInput`

## interface `DesktopAwarenessSnapshot`

## interface `DesktopActionQueueInput`

## interface `ResolveDesktopDispatchInput`

## interface `ResolveDesktopDispatchResult`

## interface `UpdateArtifactLifecycleInput`

## interface `UpdateArtifactLifecycleResult`

## interface `PersistArtifactInput`

## interface `InvalidateBindingsInput extends KernelSessionResolutionInput`

## interface `InvalidateBindingsResult`

## interface `StaleProcessLocalBindingsInput`

## interface `StaleProcessLocalBindingsResult`

## interface `SendAgentMessageInput`

## interface `SpawnBackgroundAgentInput`

## interface `SpawnBackgroundAgentResult`

## interface `DelegateAgentInput`

## interface `DelegateAgentResult`

## class `StaleAdapterBindingError extends Error`

### `constructor(message = 'Adapter binding is stale')`

## interface `AgentRuntimeKernelOptions`

## interface `SetDesktopAttentionOverrideInput`

Attention-override upsert input (kernel-owned; the store persists the row).
