# `TextInsertionSink.swift`

<small>`FloatingControlBar/VoiceTyping/TextInsertionSink.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/TextInsertionSink.swift)</small>

## struct `TextInsertionTarget : Equatable`

An exact field, caret and document revision. Text is hashed, never logged or
persisted; the AX reference only lives for the current capture/undo window.

### `isSameField(as other: Self)`

## struct `FocusedDictationText`

## enum `DictationTextReplacementResult : Equatable`

A dispatched AX request can fail or time out after changing the editor.
Only a rejection before dispatch proves that nothing was written.

## enum `TextInsertionResult : Equatable`

## protocol `DictationTextAccess : AnyObject`

### `readFocusedText()`

### `replaceSelection(_ text: String, in target: TextInsertionTarget)`

### `select(_ range: NSRange, in target: TextInsertionTarget)`

## protocol `TextInsertionSink : AnyObject`

### `paste(_ text: String, into target: TextInsertionTarget)`

Asynchronous because an editor applies an addressed write or a posted
paste on its own run loop: the insertion is read back once the editor
has had a bounded moment to apply it, never on the same turn it was
dispatched.

### `copy(_ text: String)`

### `focusTarget()`

### `undoInsertion()`

### `discardInsertionReceipt()`

## extension `TextInsertionSink`

### `undoInsertion()`

### `discardInsertionReceipt()`

## class `PasteboardTextInsertionSink : TextInsertionSink`

### `focusTarget()`

### `paste(_ text: String, into target: TextInsertionTarget)`

### `undoInsertion()`

### `discardInsertionReceipt()`

### `copy(_ text: String)`

## class `AccessibilityDictationTextAccess : DictationTextAccess`

### `readFocusedText()`

### `replaceSelection(_ text: String, in target: TextInsertionTarget)`

### `select(_ range: NSRange, in target: TextInsertionTarget)`
