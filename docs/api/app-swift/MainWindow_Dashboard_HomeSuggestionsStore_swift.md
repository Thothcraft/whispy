# `HomeSuggestionsStore.swift`

<small>`MainWindow/Dashboard/HomeSuggestionsStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Dashboard/HomeSuggestionsStore.swift)</small>

## enum `HomeSuggestionComposer`

Builds the three home ask-bar suggestion chips: a fixed universal first
question plus two personalized follow-ups generated from the user's own
memories, conversations, tasks, and goals.

## protocol `HomeSuggestionGenerating : Sendable`

## class `HomeSuggestionsStore : ObservableObject`

### `refreshIfNeeded()`

Publish the current owner's cached questions and generate fresh ones at
most once per day per owner. The owner-authorization snapshot captured
up front bounds every context fetch, the cache write, and the publish,
so a mid-generation account switch drops the result entirely. Transport
failures leave the cache untouched so a later call retries; a
successful-but-empty generation is cached to hold one attempt per day.

## enum `HomeSuggestionGenerationError : Error`

## struct `GeminiHomeSuggestionGenerator : HomeSuggestionGenerating`

## enum `ContextClassification : Equatable`

Classifies the four context fetches (nil = that fetch failed) so an
outage is distinguishable from an account that genuinely has no data.
