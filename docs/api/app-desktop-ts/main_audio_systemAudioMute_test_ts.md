# `systemAudioMute.test.ts`

<small>`main/audio/systemAudioMute.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/audio/systemAudioMute.test.ts)</small>

## type `FakeChild = EventEmitter &`

## Functions

### `reply(child: FakeChild, json: string)`

Respond with a [uint32 LE len][UTF-8 JSON] frame, like the real helper.

### `loadBridge()`

### `liveHelper(onOp?: (opcode: number, payload: string) => void)`

A helper that mutes DEVICE and answers the handshake. `onOp` observes ops.
