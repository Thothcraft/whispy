# `ChatBubble.swift`

<small>`MainWindow/Components/ChatBubble.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatBubble.swift)</small>

## enum `ChatBubbleMetadataControlMetrics`

## struct `ChatCopyKeyboardShortcut : ViewModifier`

`.keyboardShortcut` is unconditional on a `Button`, so the guard has to be
the modifier's presence rather than an argument to it.

### `body(content: Content)`

## enum `ChatBubbleMetadataHoverRegion`

## struct `ChatBubbleMetadataHoverState`

Hover ownership for the message and its metadata controls. AppKit can emit
the row exit before SwiftUI delivers the controls entry; the release token
bridges that event ordering without leaving the controls permanently shown.

## struct `ChatBubble : View`

## struct `AgentSpawnCard : View`

## struct `AgentCompletionCard : View`

## extension `ChatBubble : @preconcurrency Equatable`

## enum `ContentBlockGroup : Identifiable`

Groups consecutive tool call blocks into a single collapsible group

### `flushToolCalls()`

## struct `ToolActivityTimelineItem : Identifiable`

## enum `ToolActivityTimelinePresentation`

## struct `ToolCallsGroup : View`

Renders consecutive tool calls as one live activity rail. Each appended call
extends the rail instead of replacing the previous step with a summary.

## struct `TurnCommentaryRow : View`

Live-only model narration that preceded tools. Same rail as tool chips; dropped
when the turn settles so only the final answer remains.

## struct `ToolCallCard : View`

## extension `ChatContentBlock`

### `string(_ value: Any?)`

## struct `ToolCallStalledBanner : View`

Message-level banner that appears above a tool group when any of
its tools is `.stalled`. Tapping Cancel triggers the `onCancel`
closure passed in by `ToolCallsGroup`, which is wired to
`AgentBridge.interrupt()`.

## struct `ThinkingBlock : View`

## struct `DiscoveryCard : View`

Collapsible card that shows a brief summary with expandable full profile text
