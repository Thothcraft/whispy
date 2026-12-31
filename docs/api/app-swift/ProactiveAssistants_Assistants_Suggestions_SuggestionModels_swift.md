# `SuggestionModels.swift`

<small>`ProactiveAssistants/Assistants/Suggestions/SuggestionModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/Suggestions/SuggestionModels.swift)</small>

## enum `SuggestionCategory : String, Codable`

## struct `SuggestionGrounding : Sendable`

What Omi already knows, assembled before judgment so the model can produce a
suggestion carrying information the user does not already have on screen.

Every field is optional and best-effort: grounding must never delay a card past the
moment it is relevant, so a source that is slow or empty simply contributes nothing.

### `promptSections()`

Render for the prompt. Sections are omitted entirely when empty so the model is
never handed an encouraging-looking but vacuous heading.

## struct `ExtractedSuggestion : Codable, Sendable`

### `toDictionary()`

## enum `CodingKeys : String, CodingKey`

## struct `SuggestionResult : Codable, AssistantResult, Sendable`

### `toDictionary()`

## enum `CodingKeys : String, CodingKey`

## enum `SuggestionGateDecision : Equatable, Sendable`

Why an evaluation was or was not attempted. Returned by the pure gate so the decision
is testable without a model call, a timer, or a live screen.

## enum `SuggestionGatePolicy`

Pure, synchronous gating policy. Every branch here is mechanical — no semantics, no
model, no I/O — so the cost contract ("no context switch, no Gemini call") is provable
in a unit test.

## struct `SuggestionDailyBudget : Sendable`

Tracks how many paid evaluations happened today, so the ceiling is a real number rather
than an emergent property of how much the user switches windows.

## enum `SuggestionFramePreview`

Gemini bills an image as 768px tiles. A full-resolution window capture (up to 3000px)
is ~12 tiles; the same screen at 1280px is ~4. Judging "is there one sentence worth
saying here" does not need the extra 8 tiles, so the frame is downscaled before it is
ever sent.

## enum `SuggestionSearchTerm`

Window titles become search terms, and they routinely contain characters FTS5 treats as
syntax — parentheses, quotes, colons, hyphens. `RewindDatabase.search` passes the query
through to FTS5 without sanitizing it (unlike `ActionItemStorage.searchFTS`, which
strips its own), so an unsanitized title like `Start Page (Private Browsing)` raises
`fts5: syntax error near "("` and the whole grounding source silently drops out.

## enum `SuggestionDeliveryPolicy`

Whether a produced suggestion actually reaches the user, and if not, why.

Split out as a pure function for the same reason as `SuggestionGatePolicy`: "the model
returned a suggestion" and "the user saw a card" are different claims, and code that
conflates them will report success for a card that was silently filtered.

## enum `SuggestionDueDescription`

Turns a due date into the phrase a person would use.

Calendar-day arithmetic in the *local* timezone, deliberately: a task due 23:59 tonight
is "due today" to the user even though it is tomorrow in UTC.

## enum `SuggestionDwellAnchor`

Decides which moment the dwell clock runs from when a context switch arrives.

A context switch fires on app *or* window-title change, and plenty of apps rewrite
their own title while the user sits perfectly still: TikTok and YouTube relabel the tab
on every video, chat apps on every unread count. Anchoring dwell to each of those
restarted the clock every few seconds, so the exact contexts a distraction nudge exists
for were the ones it could never fire in. Dwell therefore tracks the app; the title is
still updated so the evaluated frame describes what is on screen now.

## enum `SuggestionCommitmentGuard`

Holds a commitment nudge to the commitments it was actually given.

The prompt teaches the shape of a good nudge with worked examples, and a model that has
nothing to nudge about will reproduce one of those examples as though it were the user's
own — with high confidence, because a polished example reads as a confident sentence.
That failure mode is invisible to the confidence bar (the fabricated card scores *above*
grounded ones) and invisible to dedup (it is novel every time), so it has to be caught
by asking the only question that distinguishes it: is the work it names in OPEN
COMMITMENTS at all?

Only `commitment` is checked. The other categories are about what is on screen, which is
evidence the model can see and this guard cannot.

## enum `SuggestionDeduplication`

Suppresses repeats of recent suggestions. Comparison is token-overlap based rather
than exact-string, because the model rephrases the same idea across context switches.

## struct `Remembered : Equatable, Sendable`

A delivered suggestion, remembered with its category so trimming can retain task
nudges at levels whose screen-nudge window is deliberately empty.

## enum `SuggestionPacing`

Pacing knobs for the suggestion assistant, derived from the user's notification
frequency level. Maximum (5) is deliberately relentless — the user asked for a nudge
within seconds of opening a leisure app and another one under half a minute later for
as long as it stays open. Every other level keeps the long-standing calm defaults,
byte-for-byte: this enum is the only place the two regimes are allowed to differ.
