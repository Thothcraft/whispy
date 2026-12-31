# `ChatTurnFailureNotice.swift`

<small>`Chat/ChatTurnFailureNotice.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatTurnFailureNotice.swift)</small>

## struct `ChatTurnFailureNotice : Equatable, Sendable`

What a chat turn that failed leaves behind in the transcript.

A failed turn used to leave nothing durable. The assistant row a turn stages
is empty until output arrives; `projectJournalTurns` deletes an empty
`.failed` row as a placeholder; and the only account of the failure was
`ChatProvider.errorMessage` / `currentError` — one slot for the whole
provider, dismissible, overwritten by the next turn and gone on relaunch.
Six consecutive failures therefore read as six consecutive questions with no
answers between them and one card at the bottom: the reader cannot tell
which question failed, and reloading loses even that.

The marker this type produces is written onto the failing turn's own
assistant row and journaled with it, so it is per-turn, ordered and durable.
The policy lives here rather than in `ChatProvider` on purpose: what counts
as a failure, what the reader is told, and what the row persists are
decisions a type can own and a test can drive without a provider, while the
coordinator keeps only the decision to record one.

### `transcriptContent(partialText: String)`

What the turn's assistant row persists: whatever the turn managed to
produce, then why it stopped.

A row that kept a partial answer must still say it did not finish, and a
row that produced nothing must not be left empty — an empty `.failed` row
is deleted by the journal projection as a placeholder, which is exactly
how a failed turn used to leave its question orphaned.
