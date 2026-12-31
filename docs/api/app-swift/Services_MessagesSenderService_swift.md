# `MessagesSenderService.swift`

<small>`Services/MessagesSenderService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/MessagesSenderService.swift)</small>

## enum `MessageSendService : String, Sendable`

Sends iMessage/SMS through Messages.app.

The recipient handle, body, and attachment path are passed as `argv` rather
than interpolated into the script — a message body is attacker-influenced
text (it can come from a conversation the agent just read) and must never
reach the AppleScript compiler as source.

## struct `MessageSendOutcome : Sendable`

## enum `MessagesSenderError : LocalizedError`

## enum `MessagesSenderService`
