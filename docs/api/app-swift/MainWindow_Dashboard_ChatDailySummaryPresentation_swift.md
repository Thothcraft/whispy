# `ChatDailySummaryPresentation.swift`

<small>`MainWindow/Dashboard/ChatDailySummaryPresentation.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Dashboard/ChatDailySummaryPresentation.swift)</small>

## enum `ChatDailySummaryPresentation`

Pure text rules for the daily summary card in Chat.

Mobile shows the day as a pill ("Today", "Yesterday", or the weekday and date) rather than the
raw `YYYY-MM-DD` the backend sends. The rules live here, away from any view, because the only
thing that can go wrong with them is arithmetic: a UTC-midnight date rendered in the wrong zone
reads as the previous evening, and "Yesterday" computed by subtracting 86 400 seconds is wrong
on the two days a year that are not 24 hours long. Both are calendar questions, so both are
answered with `Calendar.dateComponents` against an injected `now`.
