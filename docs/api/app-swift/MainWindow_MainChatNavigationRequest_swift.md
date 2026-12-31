# `MainChatNavigationRequest.swift`

<small>`MainWindow/MainChatNavigationRequest.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/MainChatNavigationRequest.swift)</small>

## struct `MainChatAutoSendRequest`

## class `MainChatNavigationRequestStore`

## enum `DraftDisposition`

### `reserve()`

### `consume()`

Returns whether a request was pending, and clears it. The draft survives
this call so a shell that consumes the navigation before its composer is
mounted still finds the text when the composer appears.

### `consumeDraft(existingDraft: String = "")`

Returns the pending composer draft, and clears it. Exactly one composer
takes it; a second caller gets `nil`. `existingDraft` defaults to empty
so plain replace-style callers can omit it.

### `consumeAutoSendRequest()`

Takes a Siri-origin question exactly once after rechecking its owner.

### `consumeAttachment()`

Returns the pending attachment, and clears it. Taken together with the
draft: a request is one unit, and the composer that takes the text is
the one that stages the image.

## extension `Notification .Name`

## extension `AppDelegate`
