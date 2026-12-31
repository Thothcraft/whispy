# `ChatProvider+AssistantTextNormalization.swift`

<small>`Providers/ChatProvider+AssistantTextNormalization.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatProvider+AssistantTextNormalization.swift)</small>

## extension `ChatProvider`

The projection of a streaming assistant answer: the follow-up tail
withheld and sentence spacing normalized. Applied on every streaming
flush over the whole accumulated answer, so it is kept regex-cached and
allocation-light. Split out of `ChatProvider.swift`, which is bounded by
the agent-runtime convergence ratchet.

### `flushProseRegion()`

### `appendProse(_ upperBound: String.Index)`
