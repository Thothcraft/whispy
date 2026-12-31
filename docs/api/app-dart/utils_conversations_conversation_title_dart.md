# `conversation_title.dart`

<small>`utils/conversations/conversation_title.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/conversations/conversation_title.dart)</small>

## class `UntitledConversationTelemetry`

Reports each missing-title/no-transcript fallback at most once per conversation, surface and
app session. Only bounded properties leave the device: surface, an age bucket and whether a
retry was offered — never the id, title or transcript.

### `resetForTest()`

### `ageBucketFor(DateTime createdAt, DateTime now)`

## Functions

### `transcriptFallbackTitle(ServerConversation conversation)`

Last-resort title for a legacy kept row the server left untitled. A port of the server's
`deterministic_minimum_title` transcript branch, pinned by
`contracts/parity/deterministic_title.json`: the non-blank segment texts joined with spaces,
whitespace collapsed, cut after the first `.`/`!`/`?`, then cut to 60 code points on a word
boundary (a hard cut for one unbroken token), with no ellipsis. Null when the payload carries no
transcript text; the server's time label depends on the user's zone and stays server-side.

### `presentableConversationTitleOrFallback(ServerConversation conversation, AppLocalizations l10n)`

The repaired title for secondary surfaces (rows, search, share subject), with no untitled
telemetry. A stored title that repairs to nothing (it was only debris) falls back like an untitled
one; an empty stored title stays empty, as these surfaces always rendered it.
