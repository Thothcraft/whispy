# `AppleMailReaderService.swift`

<small>`Services/AppleMailReaderService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/AppleMailReaderService.swift)</small>

## struct `MailMessageRecord : Identifiable, Sendable`

Read-only access to the local Apple Mail index (`~/Library/Mail/V*/MailData/Envelope Index`).

Mirrors `AppleNotesReaderService` and `MessagesReaderService`: the store
belongs to another app, so it is opened read-only and every failure is
classified into a reason code the agent can act on rather than a raw SQLite
error. Full Disk Access is the usual cause of a denial.

**Headers only, never bodies.** Message bodies live beside this index as
`.emlx` files on disk; this reader never opens them. Subject, sender, and
date are enough to say what is waiting for the user, and reading the full
text of their mail to answer that is a far larger disclosure than the
question needs.

`OMI_MAIL_ENVELOPE_DB` overrides the store path so contract tests run against
a fixture instead of the developer's real mail.

## enum `AppleMailReaderError : LocalizedError`

## enum `AppleMailConnectionStatus : Equatable`

Result of a functional connection probe, per INV-INT-1 §3/§4. Distinct from
a stored "connected" flag: it means the index was read just now.

## actor `AppleMailReaderService`

### `columns(of table: String)`

### `readRecentMessages(limit: Int, storeOverride: URL? = nil)`

`storeOverride` exists so the automation-bridge probe can point at a
fixture (or a deliberately absent) index without mutating process
environment shared with the rest of the app.

### `connectionStatus(storeOverride: URL? = nil)`

The functional probe INV-INT-1 requires: "connected" means the index
answered a query just now, not that it once did.

## struct `EnvelopeSchema : Sendable`

Columns this reader needs, and the ones it can do without.

Mail's schema is Apple's private business and has changed across releases.
Probing it means an OS update degrades to a legible "format not
recognized" instead of a raw SQLite error mid-query — and the optional
columns let the reader keep working with less rather than fail outright.
