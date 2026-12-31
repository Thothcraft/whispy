# `mainChat.ts`

<small>`main/ipc/mainChat.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/ipc/mainChat.ts)</small>

## interface `MainChatTurnDeps`

## Functions

### `defaultDeps()`

### `broadcast(event: MainChatEvent)`

### `parsePayload(event: AgentEvent)`

### `parseKernelEvidence(resultJson: string | null)`

### `generateClientId()`

A per-send client id, unique so `run.queued` can be correlated to this send.
