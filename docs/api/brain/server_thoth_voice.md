# `server.thoth.voice`

<small>`server/thoth/voice.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/voice.py)</small>

Short-lived owner tickets. Audio stays in memory, never in the capture or event stores.

**`MAX_PCM`** = `16000 * 2 * 60`


## class `Session`

### `__init__(self, ws, rt, source)`

### `async send(self, kind, **payload)`

### `async stop(self, notify = True)`

### `async preview(self, data)`

### `async speak(self, phrase)`

### `async respond(self, data)`

### `async receive(self)`

## Functions

### `transcribe(audio)`

### `wav(pcm)`

### `issue(rt, source)`

### `async connect(ws, rt)`
