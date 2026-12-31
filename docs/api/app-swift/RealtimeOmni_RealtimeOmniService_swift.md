# `RealtimeOmniService.swift`

<small>`RealtimeOmni/RealtimeOmniService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/RealtimeOmni/RealtimeOmniService.swift)</small>

## protocol `RealtimeOmniServiceDelegate : AnyObject`

### `omniDidConnect()`

### `omniDidReceiveInputTranscript(_ text: String, isFinal: Bool, itemID: String?)`

`itemID` is the provider's stable per-utterance id (OpenAI `item_id`) when
available, else nil. Consumers dedup relay re-deliveries by this id, NOT by
text, so legitimately repeated phrases within a turn are not dropped.

### `omniDidReceiveAudio(_ pcm24k: Data)`

### `omniDidFinishTurn()`

### `omniDidError(_ message: String)`

## class `RealtimeOmniService : NSObject, @unchecked Sendable`

### `start()`

### `stop()`

### `sendAudio(_ pcm: Data)`

### `commitInputTurn()`

Signal end of the user's PTT turn.

### `speak(_ text: String)`

Speak `text` through the omni model's native voice.

## extension `RealtimeOmniService : URLSessionWebSocketDelegate`

### `urlSession(_ session: URLSession, task: URLSessionTask, didCompleteWithError error: Error?)`
