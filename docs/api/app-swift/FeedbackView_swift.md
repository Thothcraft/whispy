# `FeedbackView.swift`

<small>`FeedbackView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FeedbackView.swift)</small>

## class `FeedbackWindow`

## struct `FeedbackView : View`

SwiftUI view for collecting user feedback and sending logs

## struct `PersistedReport : Equatable`

A persisted report plus whether the redacted diagnostics bundle made it
into the file. `diagnosticsIncluded == false` is a partial success the
confirmation sheet must disclose, never paper over.

## Functions

### `feedbackReportTitle(for _: String)`

Stable report title for user feedback. Shared by the real `submitFeedback()`
path and the non-prod dry-run bridge action so the dry-run can never drift
from the title the real submit logs (SET-02).
