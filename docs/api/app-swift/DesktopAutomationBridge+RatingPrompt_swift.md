# `DesktopAutomationBridge+RatingPrompt.swift`

<small>`DesktopAutomationBridge+RatingPrompt.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/DesktopAutomationBridge+RatingPrompt.swift)</small>

## extension `DesktopAutomationActionRegistry`

Rating-prompt automation actions: inspect and drive the one-time
"rate Omi Desktop" bar without cursor clicks. `rating_prompt_submit`
goes through the same `RatingPromptManager.submit` the star buttons call,
so exercising it covers the production path.

### `registerRatingPromptActions()`
