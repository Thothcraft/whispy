# `RatingPrompt.swift`

<small>`RatingPrompt.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/RatingPrompt.swift)</small>

## enum `RatingPromptPolicy`

Decides when the one-time "rate Omi Desktop" ask is due. Pure so the
trigger contract stays unit-testable: the prompt appears once the user has
asked their 3rd question (or the server-configured threshold), and never
again after a submit or a dismiss.

## class `RatingPromptManager : ObservableObject`

### `flagsDidUpdate()`

### `ownerDidChange()`

The signed-in owner changed (switch, sign-in, sign-out): recompute all
cached state for the NEW owner's keys immediately — cached isVisible /
thank-you from the previous account must never survive a switch.

### `recordQuestionAsked()`

### `submit(rating: Int)`

### `submitPendingComment(_ comment: String)`

Send button: complete the pending low score with the typed comment.

### `skipPendingComment()`

Skip button: complete the pending low score with an empty comment.

### `closeThankYou()`

### `referFriend()`

### `dismiss()`

### `seedFromHistoryIfNeeded()`

### `resetForTesting()`

Automation/testing hook: rewind the persisted state so the real trigger
path can be exercised repeatedly on a dev bundle.

### `startConfigPolling()`

Fetch the CSAT config now, then every `configPollInterval` while signed
in — same cadence as RemotePromptEngine, called from the same launch
`.task` next to `seedFromHistoryIfNeeded()`.

### `refreshConfigFromServer()`

## enum `RatingPromptLayout`

Shared geometry for the prompt bars. The dismiss control is the one the
user reaches for when they do not want to answer, so it carries a hit area
larger than its glyph.

## enum `RatingPromptButtonStyle`

## struct `RatingPromptBar : View`

Closable sticky bar pinned to the bottom of the main window asking
"How would you rate Omi Desktop?" with 1–5 stars.
