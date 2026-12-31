# `GmailReaderService.swift`

<small>`GmailReaderService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/GmailReaderService.swift)</small>

## struct `GmailEmail : Identifiable`

## enum `GmailReaderError : LocalizedError`

## enum `GmailConnectionStatus : Equatable`

## enum `GmailFetchOutcome : Equatable`

## struct `GmailAttempt : Equatable`

## enum `GmailFailureClass : String, Equatable`

### `asError(summary: String?)`

## enum `GmailOutcomeParser`

## actor `GmailReaderService`

### `verifyConnection(userInitiated: Bool = false)`

### `synthesizeFromEmails(emails: [GmailEmail])`

Synthesize profile memories and tasks from a batch of emails.
The prompt and the model live in the backend behind POST /v1/connectors/synthesize;
this only formats the metadata rows and persists what comes back.

### `saveAsMemories(emails: [GmailEmail]) async -> (saved: Int, failed: Int)`

Save fetched emails as memories via the OMI backend API.
