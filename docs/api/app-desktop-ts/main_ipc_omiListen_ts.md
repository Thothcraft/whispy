# `omiListen.ts`

<small>`main/ipc/omiListen.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/ipc/omiListen.ts)</small>

## type `Session =`

## Functions

### `getByokStore()`

### `byokSttHeaders(base: Record<string, string>)`

### `recordFed(mode: ListenMode, source: 'mic' | 'system', bytes: number)`

### `close()`

### `send()`

### `emit(ownerId: number, msg: ListenMessage)`

### `stopKeepalive(s: Session)`

### `killSession(id: string, s: Session, why: string)`

### `startSession(args: ListenStartArgs, owner: WebContents)`

### `serviceConversationSocket(s: Session)`

### `feedSession(sessionId: string, pcm: ArrayBuffer)`

### `finalizeSession(sessionId: string)`

### `stopSession(sessionId: string, ownerId?: number)`
