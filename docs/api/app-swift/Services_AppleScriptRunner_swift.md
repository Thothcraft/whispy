# `AppleScriptRunner.swift`

<small>`Services/AppleScriptRunner.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/AppleScriptRunner.swift)</small>

## struct `AppleScriptResult : Sendable`

Runs AppleScript through `osascript` with a bounded timeout.

Scripts are always passed as a single `-e` program with untrusted values
supplied as `argv` arguments. Interpolating agent- or contact-derived text
into script source would let a message body containing AppleScript escape
into executable code, so callers must use `arguments` for every value that
did not come from a literal in this repository.

## enum `AppleScriptRunnerError : LocalizedError`

## enum `AppleScriptRunner`
