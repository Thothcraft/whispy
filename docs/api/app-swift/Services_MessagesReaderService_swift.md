# `MessagesReaderService.swift`

<small>`Services/MessagesReaderService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/MessagesReaderService.swift)</small>

## struct `MessageChatRecord : Identifiable, Sendable`

Read-only access to the local Messages store (`~/Library/Messages/chat.db`).

Mirrors `AppleNotesReaderService`: the store belongs to another app, so the
database is opened read-only and every failure is classified into a reason
code the agent can act on rather than a raw SQLite error. Full Disk Access is
the usual cause of a denial.

`OMI_MESSAGES_DB` overrides the store path so contract tests run against a
fixture database instead of the developer's real message history.

## struct `MessageRecord : Identifiable, Sendable`

## enum `MessagesReaderError : LocalizedError`

## actor `MessagesReaderService`

### `listChats(limit: Int, storeOverride: URL? = nil)`

`storeOverride` exists so the automation-bridge probe can point at a
fixture (or a deliberately absent) database without mutating process
environment shared with the rest of the app.

## enum `StorePresence`

Whether the store is there, missing, or being withheld.

`FileManager.fileExists` cannot tell the last two apart: when TCC refuses
the lookup for a protected path it reports false for a file that is really
there. Reading errno directly keeps a missing store ("Messages was never
signed in here") distinct from a withheld one ("grant Full Disk Access"),
which is the difference between a dead end and a fixable prompt.
