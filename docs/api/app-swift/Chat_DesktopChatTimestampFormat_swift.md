# `DesktopChatTimestampFormat.swift`

<small>`Chat/DesktopChatTimestampFormat.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/DesktopChatTimestampFormat.swift)</small>

## enum `DesktopChatTimestampFormat`

Single formatter for timestamps that reach the chat model.

SQLite DATETIME / GRDB `Date` cells are UTC-naive. Presenting that wall-clock
as if it were local made Desktop Chat quote 7:59 PM for a 3:59 PM Eastern
event (#12321). Format in an injected `TimeZone` and always include a zone
token so the model cannot invent an unlabeled local time.

## enum `SQLDayBounds`

Local calendar-day bounds expressed as UTC instants so WHERE clauses stay UTC-vs-UTC.
